--!strict
-- ================================================================
--  "In This Town, Telling The Truth Makes Your Treehouse Grow"
--  Cinematic player: press Play in Studio and the short runs by itself.
--  Same timeline / rig / camera maths as preview/engine.js, so what you saw in the preview is what Studio plays.
--  R = restart.  Settings: ReplicatedStorage.Short.Config
-- ================================================================
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")
local StarterGui = game:GetService("StarterGui")
local Lighting = game:GetService("Lighting")
local SoundService = game:GetService("SoundService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Short = ReplicatedStorage:WaitForChild("Short")
local Config = require(Short:WaitForChild("Config")) :: any
local Story = require(Short:WaitForChild("StoryData")) :: any
local GroupData = require(Short:WaitForChild("GroupData")) :: any
local Poses = require(Short:WaitForChild("Poses"))
local Faces = require(Short:WaitForChild("Faces"))

local player = Players.LocalPlayer
local camera = workspace.CurrentCamera
local mapFolder = workspace:WaitForChild("Map")

local rad = math.rad
local function rgb(c: { number }): Color3
	return Color3.fromRGB(c[1], c[2], c[3])
end
local function v3(a: { number }): Vector3
	return Vector3.new(a[1], a[2], a[3])
end
local function angles(r: { number }?): CFrame
	if not r then
		return CFrame.identity
	end
	return CFrame.Angles(rad(r[1]), rad(r[2]), rad(r[3]))
end

-- hide all default UI so only the film is on screen
task.spawn(function()
	for _ = 1, 20 do
		local ok = pcall(function()
			StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.All, false)
		end)
		if ok then
			break
		end
		task.wait(0.25)
	end
end)
pcall(function()
	(UserInputService :: any).MouseIconEnabled = false
end)

-- ------------------------------------------------------------------ cast (R6, anchored, posed by forward kinematics)
local castFolder = Instance.new("Folder")
castFolder.Name = "Cast"
castFolder.Parent = workspace

local function newPart(name: string, size: Vector3, color: Color3, parent: Instance, shape: string?, material: Enum.Material?): BasePart
	local p = Instance.new("Part")
	p.Name = name
	p.Anchored = true
	p.CanCollide = false
	p.CanTouch = false
	p.CanQuery = false
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.Material = material or Enum.Material.SmoothPlastic
	p.Color = color
	if shape == "Ball" then
		if math.abs(size.X - size.Y) < 1e-4 and math.abs(size.X - size.Z) < 1e-4 then
			p.Shape = Enum.PartType.Ball
		else
			-- Roblox Balls are always round: use a sphere mesh stretched to the box for ovals (hats, hair buns)
			local m = Instance.new("SpecialMesh")
			m.MeshType = Enum.MeshType.Sphere
			m.Parent = p
		end
	elseif shape == "Cylinder" then
		p.Shape = Enum.PartType.Cylinder
	end
	p.Size = size
	p.Parent = parent
	return p
end

type Extra = { a: any, part: BasePart, host: string, offset: CFrame }
type Char = {
	id: string, c: any, s: number, model: Model,
	limbs: { [string]: BasePart }, head: BasePart, facePart: BasePart?, faceGui: SurfaceGui?, decal: Decal?,
	variants: { [string]: Frame }, faceKey: string, extras: { Extra }, blinkOff: number,
}
local cast: { Char } = {}

local LIMBS: { { any } } = {
	{ "Torso", Vector3.new(2, 2, 1), "shirt" },
	{ "Left Arm", Vector3.new(1, 2, 1), "arms" },
	{ "Right Arm", Vector3.new(1, 2, 1), "arms" },
	{ "Left Leg", Vector3.new(1, 2, 1), "pants" },
	{ "Right Leg", Vector3.new(1, 2, 1), "pants" },
}

local castIds = {}
for id in Story.cast do
	table.insert(castIds, id)
end
table.sort(castIds)

for _, id in castIds do
	local c = Story.cast[id]
	local s: number = c.scale
	local model = Instance.new("Model")
	model.Name = c.name or id
	model.Parent = castFolder
	local limbs: { [string]: BasePart } = {}
	for _, L in LIMBS do
		limbs[L[1] :: string] = newPart(L[1] :: string, (L[2] :: Vector3) * s, rgb(c[L[3] :: string]), model)
	end
	local skin = rgb(c.skin)
	local head = newPart("Head", Vector3.new(2, 1, 1) * s, skin, model)
	local hm = Instance.new("SpecialMesh")
	hm.MeshType = Enum.MeshType.Head
	hm.Scale = Vector3.new(1.25, 1.25, 1.25)
	hm.Parent = head

	local ch: Char = {
		id = id, c = c, s = s, model = model, limbs = limbs, head = head,
		variants = {}, faceKey = "", extras = {},
		blinkOff = (string.byte(id, 1) * 0.37 + #id * 1.3) % 3,
	}
	-- face: decal on the head (wraps like real Roblox faces) if one is configured, else drawn GUI face
	local anyDecal = false
	for _, idv in Config.FACE_DECALS do
		if idv ~= "" then
			anyDecal = true
		end
	end
	if anyDecal then
		local d = Instance.new("Decal")
		d.Face = Enum.NormalId.Front
		d.Parent = head
		ch.decal = d
	end
	local fp = newPart("FacePlane", Vector3.new(1.1 * s, 1.1 * s, 0.05), skin, model)
	fp.Transparency = 1
	fp.CastShadow = false
	local g = Instance.new("SurfaceGui")
	g.Face = Enum.NormalId.Front
	g.SizingMode = Enum.SurfaceGuiSizingMode.FixedSize
	g.CanvasSize = Vector2.new(256, 256)
	g.LightInfluence = 1
	g.Brightness = 1
	g.ClipsDescendants = false
	g.Parent = fp
	ch.facePart = fp
	ch.faceGui = g

	for _, a in c.parts or {} do
		local hostName: string = a.on
		local p = newPart("Acc", v3(a.size) * s, rgb(a.color), model, a.shape, if a.mat == "Metal" then Enum.Material.Metal else nil)
		table.insert(ch.extras, { a = a, part = p, host = hostName, offset = CFrame.new(v3(a.pos) * s) * angles(a.rot) })
	end
	table.insert(cast, ch)
end

-- ------------------------------------------------------------------ track evaluation (same as evalTrack in engine.js)
type TrackState = { pos: Vector3, yaw: number, a: string, prevA: string?, blendW: number, f: string, look: string?, wph: number, wamp: number }

local function p3(p: { number }): Vector3
	if #p == 3 then
		return Vector3.new(p[1], p[2], p[3])
	end
	return Vector3.new(p[1], 0, p[2])
end

local OFFSTAGE = { { t = 0, p = { 0, -500 }, yaw = 0 } }

local gaitCache: { [any]: { ph: { number }, amp: { number }, rate: { number } } } = {}

-- cumulative walk phase per key, tied to distance walked (same as engine.js)
local function gaitFor(keys: { any }, sc: number)
	local g = gaitCache[keys]
	if g then
		return g
	end
	g = { ph = { 0 }, amp = { 1 }, rate = { 0 } }
	for j = 2, #keys do
		local A, B = p3(keys[j - 1].p), p3(keys[j].p)
		local L = if keys[j].cut then 0 else math.sqrt((B.X - A.X) ^ 2 + (B.Z - A.Z) ^ 2)
		local dt = math.max(1e-3, keys[j].t - keys[j - 1].t)
		local amp = math.clamp((L / dt) / (5.5 * sc), 0.35, 1.15)
		local rate = (math.pi * 2) / (5.1 * sc * amp)
		g.amp[j] = amp
		g.rate[j] = rate
		g.ph[j] = g.ph[j - 1] + L * rate
	end
	gaitCache[keys] = g
	return g
end

local function evalTrack(keys: { any }, t: number, sc: number?): TrackState
	local i = 1
	while i + 1 <= #keys and keys[i + 1].t <= t do
		i += 1
	end
	local k = keys[i]
	local pos = p3(k.p)
	local yaw: number = k.yaw
	local n = keys[i + 1]
	if n and not n.cut and t > k.t then
		local u = math.min(1, (t - k.t) / (n.t - k.t))
		pos = pos:Lerp(p3(n.p), u)
		local dy = ((n.yaw - k.yaw + 540) % 360) - 180
		yaw = k.yaw + dy * u
	end
	local a, f, prevA = nil, nil, nil
	for j = 1, i do
		if j == i then
			prevA = a
		end
		if keys[j].a then
			a = keys[j].a
		end
		if keys[j].f then
			f = keys[j].f
		end
	end
	local blendW = if k.cut or not prevA or prevA == a then 1 else math.min(1, (t - k.t) / 0.25)
	local g = gaitFor(keys, sc or 1)
	local kp = p3(k.p)
	local seg = if n and not n.cut then i + 1 else i
	local wph = g.ph[i] + math.sqrt((pos.X - kp.X) ^ 2 + (pos.Z - kp.Z) ^ 2) * (g.rate[seg] or 0)
	local wamp = g.amp[seg] or 1
	return { pos = pos, yaw = yaw, a = a or "idle", prevA = prevA, blendW = blendW, f = f or "smile", look = k.look, wph = wph, wamp = wamp }
end

local function updateCast(t: number)
	for _, ch in cast do
		local s = ch.s
		local st = evalTrack(Story.tracks[ch.id] or OFFSTAGE, t, s)
		local wph = st.wph + (ch.blinkOff or 0)
		local P = Poses.get(st.a, t + ch.blinkOff, wph, st.wamp)
		if st.blendW < 1 and st.prevA then
			P = Poses.blend(Poses.get(st.prevA, t + ch.blinkOff, wph, st.wamp), P, st.blendW)
		end
		local torso = CFrame.new(st.pos.X, st.pos.Y + P.ty * s + P.bob * s, st.pos.Z)
			* CFrame.Angles(0, rad(st.yaw), 0)
			* CFrame.Angles(rad(-P.lean), 0, 0)
		local cfs: { [string]: CFrame } = {
			["Torso"] = torso,
			["Right Arm"] = torso * CFrame.new(1.5 * s, 0.5 * s, 0) * CFrame.Angles(rad(P.ra[1]), 0, 0) * CFrame.Angles(0, 0, rad(P.ra[2])) * CFrame.new(0, -0.5 * s, 0),
			["Left Arm"] = torso * CFrame.new(-1.5 * s, 0.5 * s, 0) * CFrame.Angles(rad(P.la[1]), 0, 0) * CFrame.Angles(0, 0, rad(P.la[2])) * CFrame.new(0, -0.5 * s, 0),
			["Right Leg"] = torso * CFrame.new(0.5 * s, -1 * s, 0) * CFrame.Angles(rad(P.rl[1]), 0, 0) * CFrame.Angles(0, 0, rad(P.rl[2])) * CFrame.new(0, -1 * s, 0),
			["Left Leg"] = torso * CFrame.new(-0.5 * s, -1 * s, 0) * CFrame.Angles(rad(P.ll[1]), 0, 0) * CFrame.Angles(0, 0, rad(P.ll[2])) * CFrame.new(0, -1 * s, 0),
		}
		local headCF = torso * CFrame.new(0, 1 * s, 0) * CFrame.Angles(0, rad(P.head[2]), 0) * CFrame.Angles(rad(P.head[1]), 0, 0) * CFrame.new(0, 0.5 * s, 0)
		cfs["Head"] = headCF
		for name, part in ch.limbs do
			part.CFrame = cfs[name]
		end
		ch.head.CFrame = headCF
		if ch.facePart then
			ch.facePart.CFrame = headCF * CFrame.new(0, 0, -Config.FACE_Z * s)
		end
		for _, e in ch.extras do
			local visible = true
			if e.a.show then
				visible = false
				for _, w in e.a.show do
					if t >= w[1] and t < w[2] then
						visible = true
					end
				end
			end
			e.part.Transparency = if visible then 0 else 1
			e.part.CFrame = cfs[e.host] * e.offset
		end
		-- face: blink every 3.3 s for 0.13 s
		local blink = ((t + ch.blinkOff) % 3.3) < 0.13
		local decalId = Config.FACE_DECALS[st.f]
		local useDecal = ch.decal ~= nil and decalId ~= nil and decalId ~= ""
		local key = st.f .. (if blink then "b" else "") .. (st.look or "") .. (if useDecal then "D" else "")
		if key ~= ch.faceKey then
			ch.faceKey = key
			for _, fr in ch.variants do
				fr.Visible = false
			end
			if useDecal then
				(ch.decal :: Decal).Texture = decalId
			else
				if ch.decal then
					(ch.decal :: Decal).Texture = ""
				end
				local fr = ch.variants[key]
				if not fr then
					fr = Faces.build(ch.faceGui :: SurfaceGui, Story.faces[st.f] or Story.faces.smile, rgb(ch.c.skin), blink, st.look)
					ch.variants[key] = fr
				end
				fr.Visible = true
			end
		end
	end
end

-- ------------------------------------------------------------------ live map groups (tree growth, plane, clock, fish)
type GroupItem = { it: any, part: BasePart }
local groups: { { spec: any, items: { GroupItem } } } = {}
local groupsFolder = mapFolder:WaitForChild("Groups")
for gid, gd in GroupData do
	local f = groupsFolder:WaitForChild(gid, 10)
	if not f then
		continue
	end
	local items = {}
	for _, it in gd.items do
		local part = f:FindFirstChild(it.name)
		if part and part:IsA("BasePart") then
			table.insert(items, { it = it, part = part })
		end
	end
	table.insert(groups, { spec = gd.spec, items = items })
end

local function lerpTrack(track: { any }, t: number): any
	if t <= track[1][1] then
		return track[1]
	end
	for i = 1, #track - 1 do
		local a, b = track[i], track[i + 1]
		if t <= b[1] then
			local u = (t - a[1]) / math.max(1e-6, b[1] - a[1])
			local out: { any } = { t }
			for j = 2, #a do
				local va, vb = a[j], b[j]
				if type(va) == "table" then
					out[j] = { va[1] + (vb[1] - va[1]) * u, va[2] + (vb[2] - va[2]) * u, va[3] + (vb[3] - va[3]) * u }
				else
					out[j] = va + (vb - va) * u
				end
			end
			return out
		end
	end
	return track[#track]
end

local function updateGroups(t: number)
	for _, g in groups do
		local spec = g.spec
		if spec.type == "tree" then
			local st = lerpTrack(spec.track, t)
			local Hh, k = st[2], st[3]
			local bx, bz = spec.base[1], spec.base[3]
			local finalH = spec.track[#spec.track][2]
			for _, gi in g.items do
				local it, part = gi.it, gi.part
				if it.gr == "trunk" then
					part.Size = Vector3.new(Hh, spec.d0 * k, spec.d0 * k)
					part.CFrame = CFrame.new(bx, Hh / 2, bz) * angles(it.r)
				elseif it.gr == "top" then
					part.Size = v3(it.z) * k
					part.CFrame = CFrame.new(bx + it.p[1] * k, Hh + it.p[2] * k, bz + it.p[3] * k) * angles(it.r)
				else -- final: the finished house only appears once fully grown
					part.Transparency = if Hh >= finalH - 0.5 then it.t else 1
				end
			end
		elseif spec.type == "scale" then
			-- the whole group scales about spec.base by k (track: {{t, k}, ...})
			local k = lerpTrack(spec.track, t)[2]
			local b = v3(spec.base)
			for _, gi in g.items do
				local it = gi.it
				gi.part.Size = v3(it.z) * k
				gi.part.CFrame = CFrame.new(b + (v3(it.p) - b) * k) * angles(it.r)
			end
		else
			local o = lerpTrack(spec.track, t)[2]
			local jx, jy, jz = 0, 0, 0
			if spec.jitter and t >= spec.jitter[1] and t <= spec.jitter[2] then
				local a = spec.jitter[3]
				jx = a * math.sin(t * 97.0)
				jy = a * 0.6 * math.abs(math.sin(t * 61.0))
				jz = a * math.sin(t * 83.0 + 1)
			end
			if spec.wobble then
				jx += spec.wobble * math.sin(t * 2.1)
				jy += spec.wobble * 0.6 * math.sin(t * 3.3)
			end
			for _, gi in g.items do
				local it = gi.it
				gi.part.CFrame = CFrame.new(it.p[1] + o[1] + jx, it.p[2] + o[2] + jy, it.p[3] + o[3] + jz) * angles(it.r)
			end
		end
	end
end

-- ------------------------------------------------------------------ camera (same as cameraAt in engine.js)
local EASE: { [string]: (number) -> number } = {
	linear = function(u)
		return u
	end,
	inOut = function(u)
		return if u < 0.5 then 4 * u * u * u else 1 - ((-2 * u + 2) ^ 3) / 2
	end,
	out = function(u)
		return 1 - (1 - u) ^ 3
	end,
	["in"] = function(u)
		return u * u * u
	end,
}

local function shotAt(t: number): any
	local s = Story.shots[1]
	for _, sh in Story.shots do
		if t >= sh.t0 then
			s = sh
		end
	end
	return s
end

local function cameraAt(t: number): (Vector3, Vector3, number, any)
	local sh = shotAt(t)
	local pos: Vector3, look: Vector3, fov: number
	if sh.keys then
		local ks = sh.keys
		local i = 1
		while i + 1 <= #ks and ks[i + 1].t <= t do
			i += 1
		end
		local a, b = ks[i], ks[math.min(i + 1, #ks)]
		local u = if b.t > a.t then math.clamp((t - a.t) / (b.t - a.t), 0, 1) else 0
		pos = v3(a.pos):Lerp(v3(b.pos), u)
		look = v3(a.look):Lerp(v3(b.look), u)
		fov = a.fov + (b.fov - a.fov) * u
	else
		local u = math.clamp((t - sh.t0) / (sh.t1 - sh.t0), 0, 1)
		local e = EASE[sh.ease](u)
		pos = v3(sh.from.pos):Lerp(v3(sh.to.pos), e)
		look = v3(sh.from.look):Lerp(v3(sh.to.look), e)
		fov = sh.fov[1] + (sh.fov[2] - sh.fov[1]) * e
	end
	-- handheld shake + impact kick
	local TAU, sn = math.pi * 2, math.sin
	local a = (sh.shake or 0) * Config.SHAKE_MULT
	local kickD = 0
	if sh.kick and t >= sh.kick[1] then
		kickD = math.exp(-(t - sh.kick[1]) * 7) * sh.kick[2]
	end
	local ox = a * (0.6 * sn(TAU * 0.9 * t) + 0.4 * sn(TAU * 2.3 * t + 1.3)) + kickD * 0.22 * sn(TAU * 13 * t)
	local oy = a * (0.6 * sn(TAU * 1.1 * t + 0.7) + 0.4 * sn(TAU * 2.9 * t + 2.1)) + kickD * 0.18 * sn(TAU * 11 * t + 1)
	local oz = a * 0.5 * sn(TAU * 0.7 * t + 2.4)
	local off = Vector3.new(ox, oy, oz)
	pos += off
	look += off * 0.5
	fov *= 1 - 0.07 * kickD
	return pos, look, fov, sh
end

-- ------------------------------------------------------------------ lighting presets
local grade = Lighting:FindFirstChildOfClass("ColorCorrectionEffect") or Instance.new("ColorCorrectionEffect", Lighting)
local sky = Lighting:FindFirstChildOfClass("Sky")
local curLight = ""
local function applyLight(name: string)
	if name == curLight then
		return
	end
	curLight = name
	local L = Story.lights[name]
	Lighting.ClockTime = L.clock
	Lighting.ColorShift_Top = rgb(L.sun)
	Lighting.Brightness = L.sunPower
	Lighting.Ambient = rgb(L.ambient)
	Lighting.OutdoorAmbient = rgb(L.outdoor)
	Lighting.FogColor = rgb(L.fog)
	Lighting.FogStart = L.fogStart
	Lighting.FogEnd = L.fogEnd
	grade.Saturation = L.saturation
	grade.Contrast = L.contrast
	grade.Brightness = L.bright
	grade.TintColor = rgb(L.tint)
	if sky then
		sky.StarCount = if name == "dawn" then 3000 else 0
	end
end

-- ------------------------------------------------------------------ captions (1-2 words, pop-in, keywords coloured)
local gui = Instance.new("ScreenGui")
gui.Name = "ShortCaptions"
gui.IgnoreGuiInset = true
gui.ResetOnSpawn = false
gui.DisplayOrder = 100
gui.Parent = player:WaitForChild("PlayerGui")

local cap = Instance.new("TextLabel")
cap.AnchorPoint = Vector2.new(0.5, 0.5)
cap.Position = UDim2.fromScale(0.5, 0.66)
cap.Size = UDim2.fromScale(1, 0.12)
cap.BackgroundTransparency = 1
cap.RichText = true
cap.Font = Enum.Font.FredokaOne
cap.TextColor3 = Color3.new(1, 1, 1)
cap.Text = ""
cap.Visible = Config.SHOW_CAPTIONS
cap.Parent = gui
local stroke = Instance.new("UIStroke")
stroke.Color = Color3.new(0, 0, 0)
stroke.LineJoinMode = Enum.LineJoinMode.Round
stroke.Parent = cap
local capScale = Instance.new("UIScale")
capScale.Parent = cap
-- soft drop shadow under the caption (like the 11px offset shadow in the preview)
local shadow = cap:Clone()
shadow:ClearAllChildren()
shadow.Name = "Shadow"
shadow.TextColor3 = Color3.new(0, 0, 0)
shadow.TextTransparency = 0.45
shadow.ZIndex = 0
shadow.RichText = false
shadow.Parent = gui
local shadowStroke = stroke:Clone()
shadowStroke.Transparency = 0.45
shadowStroke.Parent = shadow
local shadowScale = Instance.new("UIScale")
shadowScale.Parent = shadow

local function esc(s: string): string
	return (s:gsub("&", "&amp;"):gsub("<", "&lt;"):gsub(">", "&gt;"))
end

local capKey = -1
local function updateCaption(t: number)
	local vp = camera.ViewportSize
	local size = math.floor(vp.X * 0.096)
	cap.TextSize = size
	shadow.TextSize = size
	stroke.Thickness = math.max(2, size * 0.065)
	shadowStroke.Thickness = stroke.Thickness
	shadow.Position = UDim2.new(0.5, 0, 0.66, math.floor(size * 0.1))
	local cur = nil
	for _, c in Story.captions do
		if t >= c.t then
			cur = c
		end
	end
	if not cur or #cur.words == 0 then
		cap.Text = ""
		shadow.Text = ""
		capKey = -1
		return
	end
	if cur.t ~= capKey then
		capKey = cur.t
		local rich, plain = {}, {}
		for _, w in cur.words do
			local word, col = w[1], w[2]
			if type(col) == "string" then
				table.insert(rich, string.format('<font color="%s">%s</font>', col, esc(word)))
			else
				table.insert(rich, esc(word))
			end
			table.insert(plain, word)
		end
		cap.Text = table.concat(rich, " ")
		shadow.Text = table.concat(plain, " ")
	end
	local u = (t - cur.t) / 0.14
	local sc = if u >= 1 then 1 elseif u < 0.6 then 0.6 + (1.12 - 0.6) * (u / 0.6) else 1.12 - 0.12 * ((u - 0.6) / 0.4)
	capScale.Scale = sc
	shadowScale.Scale = sc
end

-- ------------------------------------------------------------------ audio (optional, see Config)
local narration: Sound? = nil
local music: Sound? = nil
if Config.NARRATION_SOUND_ID ~= "" then
	local s = Instance.new("Sound")
	s.SoundId = Config.NARRATION_SOUND_ID
	s.Volume = Config.NARRATION_VOLUME
	s.Parent = SoundService
	narration = s
end
if Config.MUSIC_SOUND_ID ~= "" then
	local s = Instance.new("Sound")
	s.SoundId = Config.MUSIC_SOUND_ID
	s.Volume = Config.MUSIC_VOLUME
	s.Looped = true
	s.Parent = SoundService
	music = s
end

-- ------------------------------------------------------------------ timeline
local DURATION: number = Story.duration
local startClock = os.clock() + Config.START_DELAY
local playing = false

local function restart()
	startClock = os.clock() + Config.START_DELAY
	playing = false
	for _, s in { narration, music } do
		if s then
			s:Stop()
			s.TimePosition = 0
		end
	end
end

UserInputService.InputBegan:Connect(function(input, processed)
	if not processed and input.KeyCode == Config.RESTART_KEY then
		restart()
	end
end)

local function renderAt(t: number)
	updateGroups(t)
	updateCast(t)
	local pos, look, fov, sh = cameraAt(t)
	applyLight(sh.light)
	camera.CameraType = Enum.CameraType.Scriptable
	camera.CFrame = CFrame.lookAt(pos, look)
	camera.FieldOfView = fov
	updateCaption(t)
end

RunService:BindToRenderStep("ShortCinematic", Enum.RenderPriority.Camera.Value + 1, function()
	local now = os.clock()
	local t = math.clamp(now - startClock, 0, DURATION)
	if now >= startClock and not playing then
		playing = true
		for _, s in { narration, music } do
			if s then
				s.TimePosition = 0
				s:Play()
			end
		end
	end
	-- keep the narration locked to the picture (it drifts if a frame hitches)
	if narration and playing and narration.IsPlaying and math.abs(narration.TimePosition - t) > 0.12 then
		narration.TimePosition = t
	end
	if playing and t >= DURATION then
		cap.Text = ""
		shadow.Text = ""
		return
	end
	renderAt(t)
end)

print(string.format("[Short] %s  (%.1fs). Starts in %ds, press %s to restart.", Story.title, DURATION, Config.START_DELAY, Config.RESTART_KEY.Name))
