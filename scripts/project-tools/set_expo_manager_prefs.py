import bpy
from pathlib import Path

EXPO_MANAGER_MODULE = "bl_ext.system.expo_manager"


def print_header(text: str, level: int = 1):
    """
    Prints a header surrounded by asterisks.
    The higher the level, the more rows of asterisks above and below.
    """
    print()
    print()
    stars = '*' * max(20, len(text) + 4)
    for _ in range(level):
        print(stars)
    print(f"* {text.center(len(stars) - 4)} *")
    for _ in range(level):
        print(stars)


def set_expo_manager_project(addon_prefs):
    project_root = Path(__file__).parents[1]
    addon_prefs.project_root_dir = project_root.as_posix()
    print("Project root dir: ", addon_prefs.project_root_dir)


def enable_expo_manager_addon():
    result = bpy.ops.preferences.addon_enable(module=EXPO_MANAGER_MODULE)
    if "FINISHED" not in result:
        raise RuntimeError("Failed to enable Expo Manager")


def main():
    enable_expo_manager_addon()
    addon_prefs = bpy.context.preferences.addons[EXPO_MANAGER_MODULE].preferences
    print_header("Expo Manager Project", 1)
    set_expo_manager_project(addon_prefs)
    print_header("Writing Preferences", 1)
    bpy.ops.wm.save_userpref()
    bpy.ops.wm.quit_blender()


if __name__ == "__main__":
    main()
