--!strict
-- R6 poses in degrees. Identical to pose() in preview/engine.js.
-- ra/la/rl/ll = {pitch (forward +), roll (outward + for right side)}, head = {pitch (up +), yaw}
local Poses = {}

export type Pose = {
	ty: number, bob: number, lean: number,
	ra: { number }, la: { number }, rl: { number }, ll: { number }, head: { number },
}

local sin, abs = math.sin, math.abs
local TAU = math.pi * 2

function Poses.get(name: string, t: number, wph: number?, wamp: number?): Pose
	local P: Pose = { ty = 3, bob = 0, lean = 0, ra = { 0, 4 }, la = { 0, -4 }, rl = { 0, 0 }, ll = { 0, 0 }, head = { 0, 0 } }
	if name == "idle" then
		P.bob = 0.03 * sin(t * 2.2); P.head = { 2 * sin(t * 1.3), 3 * sin(t * 0.7) }
		P.ra = { 3 * sin(t * 1.1), 5 }; P.la = { -3 * sin(t * 1.1), -5 }
	elseif name == "walk" then
		-- gait phase is locked to distance walked (from evalTrack) so feet don't slide or treadmill
		local ph = wph or TAU * 1.75 * t
		local A = wamp or 1
		P.ra = { -42 * A * sin(ph), 4 }; P.la = { 42 * A * sin(ph), -4 }
		P.rl = { 40 * A * sin(ph), 0 }; P.ll = { -40 * A * sin(ph), 0 }
		P.bob = 0.14 * A * abs(sin(ph)); P.head = { 2, 0 }
	elseif name == "talk" then
		P.ra = { 30 + 18 * sin(t * 6), 14 }; P.la = { 8 + 6 * sin(t * 4), -8 }
		P.head = { 4 * sin(t * 7), 6 * sin(t * 2) }; P.bob = 0.03 * sin(t * 6)
	elseif name == "proud" then
		P.ra = { -8, 34 }; P.la = { -8, -34 }; P.lean = -6; P.head = { 10, 0 }; P.bob = 0.03 * sin(t * 2)
	elseif name == "speech" then
		P.ra = { 80 + 28 * sin(t * 4.5), 18 }; P.la = { 35 + 14 * sin(t * 3.2 + 1), -12 }
		P.head = { 6 + 4 * sin(t * 5), 8 * sin(t * 1.5) }; P.lean = 4; P.bob = 0.05 * abs(sin(t * 4.5))
	elseif name == "handsHips" then
		P.ra = { -6, 42 }; P.la = { -6, -42 }; P.lean = -3; P.head = { -4, 10 }
		P.rl = { 0, 6 }; P.ll = { 0, -6 }; P.bob = 0.02 * sin(t * 3)
	elseif name == "holdTray" then
		P.ra = { 88, 6 }; P.la = { 72, -14 }; P.head = { 4, 6 * sin(t * 1.4) }; P.bob = 0.03 * sin(t * 2)
	elseif name == "slideSit" then
		P.ty = 1.5; P.rl = { 90, 6 }; P.ll = { 90, -6 }
		P.ra = { 165 + 10 * sin(t * 9), 22 }; P.la = { 165 + 10 * sin(t * 9 + 1), -22 }
		P.lean = -14; P.head = { 14, 0 }
	elseif name == "climb" then
		local ph = TAU * 2.1 * t
		P.ra = { 160 + 22 * sin(ph), 6 }; P.la = { 160 - 22 * sin(ph), -6 }
		P.rl = { 28 - 26 * sin(ph), 0 }; P.ll = { 28 + 26 * sin(ph), 0 }; P.lean = 8; P.head = { 18, 0 }
	elseif name == "climbDown" then
		local ph = TAU * 1.2 * t
		P.ra = { 150 + 18 * sin(ph), 6 }; P.la = { 150 - 18 * sin(ph), -6 }
		P.rl = { 22 - 22 * sin(ph), 0 }; P.ll = { 22 + 22 * sin(ph), 0 }; P.lean = 6; P.head = { -28, 0 }
	elseif name == "wave" then
		P.ra = { 0, 150 + 26 * sin(t * 10) }; P.la = { 0, -6 }; P.head = { 6, 6 }; P.bob = 0.03 * sin(t * 3)
	elseif name == "waveHigh" then
		P.ra = { 0, 152 + 22 * sin(t * 11) }; P.la = { 0, -152 - 22 * sin(t * 11 + 1.5) }
		P.bob = 0.35 * abs(sin(t * 6)); P.head = { 14, 0 }
	elseif name == "laugh" then
		P.bob = 0.12 * abs(sin(t * 13)); P.lean = 12 + 6 * sin(t * 13)
		P.ra = { 32, 22 }; P.la = { 32, -22 }; P.head = { 10 + 8 * sin(t * 13), 0 }
	elseif name == "holdPaper" then
		P.ra = { 82, 8 }; P.la = { 0, -5 }; P.head = { 6, 0 }; P.lean = -3
	elseif name == "pointLeft" then
		P.la = { 12, -88 }; P.ra = { 0, 6 }; P.head = { 0, 28 }; P.bob = 0.02 * sin(t * 3)
	elseif name == "stumble" then
		P.lean = 12 * sin(t * 7)
		P.ra = { 20 * sin(t * 9), 65 + 30 * sin(t * 11) }; P.la = { -20 * sin(t * 9), -65 - 30 * sin(t * 10 + 1) }
		P.rl = { 16 * sin(t * 8), 6 }; P.ll = { -16 * sin(t * 8), -6 }
		P.bob = 0.12 * abs(sin(t * 8)); P.head = { 8 * sin(t * 6), 10 * sin(t * 5) }
	elseif name == "shockedPose" then
		P.ra = { 40 + 3 * sin(t * 30), 32 }; P.la = { 40 + 3 * sin(t * 31), -32 }; P.lean = -9; P.head = { 5, 0 }
	elseif name == "clap" then
		local c = abs(sin(t * 8))
		P.ra = { 84, -(20 + 14 * c) }; P.la = { 84, 20 + 14 * c }; P.head = { 8, 0 }; P.lean = -3; P.bob = 0.04 * c
	elseif name == "kick" then
		P.rl = { 78, 0 }; P.ll = { -8, 0 }; P.ra = { -35, 40 }; P.la = { 45, -30 }; P.lean = -10; P.head = { -6, 0 }
	elseif name == "dance" then
		local ph = TAU * 2 * t
		local sp = sin(ph)
		P.ra = { 95 + 70 * sp, 22 }; P.la = { 95 - 70 * sp, -22 }; P.rl = { 18 * math.max(0, sp), 8 }; P.ll = { 18 * math.max(0, -sp), -8 }
		P.bob = 0.2 * abs(sp); P.lean = 5 * sin(ph * 0.5); P.head = { 8 * sp, 16 * sin(ph * 0.5) }
	elseif name == "worm" then
		local ph = TAU * 1.6 * t
		local sp = sin(ph)
		P.ty = 0.6; P.lean = 90 + 8 * sp; P.bob = 0.3 * abs(sp)
		P.rl = { -18 - 18 * sin(ph + 1.5), 3 }; P.ll = { -18 - 18 * sin(ph + 1.5), -3 }; P.ra = { 12, 10 }; P.la = { 12, -10 }; P.head = { 84 + 8 * sp, 0 }
	elseif name == "hipBump" then
		P.ra = { 30, 70 }; P.la = { 30, -70 }; P.rl = { 0, 16 }; P.ll = { 0, -10 }; P.lean = -8; P.head = { 10, 22 }
	elseif name == "yawn" then
		P.ra = { 0, 162 + 5 * sin(t * 2) }; P.la = { 0, -162 - 5 * sin(t * 2) }; P.head = { 24, 0 }; P.lean = -10; P.bob = 0.02 * sin(t * 2)
	elseif name == "chug" then
		P.ra = { 128, -14 }; P.la = { 10, -8 }; P.head = { 30, 0 }; P.lean = -8; P.bob = 0.02 * sin(t * 6)
	elseif name == "burp" then
		P.ra = { 24, 42 }; P.la = { 24, -42 }; P.head = { 30 + 3 * sin(t * 30), 0 }; P.lean = -14
	elseif name == "holdBelly" then
		P.ra = { 42, -30 }; P.la = { 42, 30 }; P.head = { -6, 4 * sin(t * 3) }; P.lean = 5 + 2 * sin(t * 6); P.bob = 0.03 * sin(t * 6)
	elseif name == "backflip" then
		local u = (t * 1.25) % 1
		P.lean = -360 * u; P.ty = 2.4 * math.sin(math.pi * u); P.ra = { 0, 150 }; P.la = { 0, -150 }; P.rl = { 40 * math.sin(math.pi * u), 0 }; P.ll = { 40 * math.sin(math.pi * u), 0 }
	elseif name == "lookUp" then
		P.head = { 38, 0 }; P.lean = -7; P.ra = { 6, 12 }; P.la = { 6, -12 }; P.bob = 0.02 * sin(t * 2)
	elseif name == "tired" then
		P.lean = 9 + 2 * sin(t * 1.2); P.head = { -16 + 3 * sin(t * 1.2), 4 }
		P.ra = { 6, 2 }; P.la = { 6, -2 }; P.bob = 0.03 * sin(t * 1.2)
	end
	return P
end

local function L(x: number, y: number, w: number): number
	return x + (y - x) * w
end
local function L2(a: { number }, b: { number }, w: number): { number }
	return { L(a[1], b[1], w), L(a[2], b[2], w) }
end

function Poses.blend(a: Pose, b: Pose, w: number): Pose
	return {
		ty = L(a.ty, b.ty, w), bob = L(a.bob, b.bob, w), lean = L(a.lean, b.lean, w),
		ra = L2(a.ra, b.ra, w), la = L2(a.la, b.la, w), rl = L2(a.rl, b.rl, w), ll = L2(a.ll, b.ll, w),
		head = L2(a.head, b.head, w),
	}
end

return Poses
