--!strict
-- Classic Roblox 2D faces, drawn with GUI frames from the shared shape data (StoryData.faces).
-- Coordinates: x,y in [-1, 1] across the face plane, y up.  Same maths as preview/engine.js drawFace().
local Faces = {}

export type Shape = {
	k: string, x: number, y: number,
	rx: number?, ry: number?, w: number?, h: number?, rot: number?,
	r: number?, a0: number?, a1: number?,
	c: any, eye: boolean?,
}

local DARK = Color3.fromRGB(12, 12, 14)

local function toColor(c: any, skin: Color3): Color3
	if c == "skin" then
		return skin
	end
	return Color3.fromRGB(c[1], c[2], c[3])
end

-- scale coords: x -> (x+1)/2, y -> (1-y)/2 ; a length v -> v/2
local function frame(parent: Instance, cx: number, cy: number, w: number, h: number, color: Color3, z: number, round: boolean, rot: number?): Frame
	local f = Instance.new("Frame")
	f.AnchorPoint = Vector2.new(0.5, 0.5)
	f.Position = UDim2.fromScale((cx + 1) / 2, (1 - cy) / 2)
	f.Size = UDim2.fromScale(w / 2, h / 2)
	f.BackgroundColor3 = color
	f.BorderSizePixel = 0
	f.ZIndex = z
	f.Rotation = rot or 0
	if round then
		local c = Instance.new("UICorner")
		c.CornerRadius = UDim.new(0.5, 0)
		c.Parent = f
	end
	f.Parent = parent
	return f
end

-- Builds one expression variant (face + blink + look) as a container Frame.
function Faces.build(parent: Instance, shapes: { Shape }, skin: Color3, blink: boolean, look: string?): Frame
	local root = Instance.new("Frame")
	root.Size = UDim2.fromScale(1, 1)
	root.BackgroundTransparency = 1
	root.Visible = false
	root.Parent = parent
	local lookDx = if look == "left" then -0.09 elseif look == "right" then 0.09 else 0
	for i, sh in shapes do
		local z = i + 1
		if sh.eye and blink then
			if sh.k == "ell" and type(sh.c) == "table" and sh.c[1] < 50 then
				local rx = sh.rx :: number
				frame(root, sh.x, sh.y, rx * 2.4, 0.06, DARK, z, false)
			end
			continue
		end
		local dx = if sh.eye then lookDx else 0
		local col = toColor(sh.c, skin)
		if sh.k == "ell" then
			frame(root, sh.x + dx, sh.y, (sh.rx :: number) * 2, (sh.ry :: number) * 2, col, z, true)
		elseif sh.k == "rect" then
			-- canvas rotates clockwise for -rot; GUI Rotation is clockwise degrees
			frame(root, sh.x + dx, sh.y, sh.w :: number, sh.h :: number, col, z, false, -(sh.rot or 0))
		elseif sh.k == "arc" then
			local r, w = sh.r :: number, sh.w :: number
			local a0, a1 = sh.a0 :: number, sh.a1 :: number
			if a1 < a0 then
				a1 += 360
			end
			local n = math.max(4, math.floor((a1 - a0) / 12))
			local cx, cy = sh.x + dx, sh.y
			for j = 0, n - 1 do
				local t0 = math.rad(a0 + (a1 - a0) * j / n)
				local t1 = math.rad(a0 + (a1 - a0) * (j + 1) / n)
				local x0, y0 = cx + r * math.cos(t0), cy + r * math.sin(t0)
				local x1, y1 = cx + r * math.cos(t1), cy + r * math.sin(t1)
				local len = math.sqrt((x1 - x0) ^ 2 + (y1 - y0) ^ 2)
				-- angle of the segment on screen (y down) for GUI Rotation (clockwise)
				local ang = math.deg(math.atan2(-(y1 - y0), x1 - x0))
				frame(root, (x0 + x1) / 2, (y0 + y1) / 2, len + w, w, col, z, true, ang)
			end
		end
	end
	return root
end

return Faces
