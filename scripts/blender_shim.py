#!/home/user/tse/venv/bin/python
"""Minimal 'blender' command line on top of the official bpy module (PyPI)."""
import sys, runpy, os
args = sys.argv[1:]
if "--version" in args or "-v" in args:
    import bpy
    print("Blender %s" % bpy.app.version_string); sys.exit(0)
script, extra, i = None, [], 0
while i < len(args):
    a = args[i]
    if a == "--":
        extra = args[i + 1:]; break
    if a in ("--python", "-P"):
        script = args[i + 1]; i += 2; continue
    i += 1
import bpy
if "--factory-startup" in args:
    bpy.ops.wm.read_factory_settings(use_empty=False)
sys.argv = ["blender", "-b", "--python", script or "", "--"] + extra
if script:
    try:
        runpy.run_path(os.path.abspath(script), run_name="__main__")
    except SystemExit as e:
        sys.exit(e.code)
