--!strict
-- ================================================================
--  SETTINGS FOR THE SHORT  (edit these in Studio)
-- ================================================================
local Config = {}

-- Seconds to wait after pressing Play before the short starts (time to hit "record").
Config.START_DELAY = 3

-- Press this key during Play to restart the short from the beginning.
Config.RESTART_KEY = Enum.KeyCode.R

-- Burn the captions into the Roblox render. Set false if you add captions in CapCut instead.
Config.SHOW_CAPTIONS = true

-- Optional: upload narration_1.3x.mp3 to Roblox (Creator Hub > Audio) and paste its id here,
-- e.g. "rbxassetid://1234567890". Leave "" to add the voice in your editor instead.
Config.NARRATION_SOUND_ID = ""
Config.NARRATION_VOLUME = 1
Config.MUSIC_SOUND_ID = "" -- optional background music from the Creator Store
Config.MUSIC_VOLUME = 0.25

-- Faces: by default faces are drawn with GUI shapes (no uploads needed, supports blinking).
-- For a perfect wrap around the head, upload the PNGs from /faces as Decals and paste ids here,
-- e.g. smile = "rbxassetid://123". Any expression left "" keeps the drawn version.
Config.FACE_DECALS = {
	smile = "", neutral = "", happy = "", laugh = "", nervous = "", smug = "",
	shocked = "", angry = "", sad = "", determined = "", tired = "", crumbs = "",
} :: { [string]: string }

-- How far in front of the head centre the drawn face sits (studs, before character scale).
-- Nudge between 0.60 and 0.66 if the face floats or clips on your Studio version.
Config.FACE_Z = 0.625


-- Camera handheld multiplier (0 = locked off, 1 = as designed, 2 = shakier)
Config.SHAKE_MULT = 1

return Config
