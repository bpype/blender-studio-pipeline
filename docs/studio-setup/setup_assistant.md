# Setup Assistant

Download the
[project-tools release package](https://projects.blender.org/studio/blender-studio-tools/releases/download/project-tools/project-tools.zip)
and run `setup_assistant.py` to initialize a project. The assistant:

- connects to Kitsu and selects a project;
- creates the base project folders and copies the
  [Project Tools](/tools/scripts/project-tools/overview.md);
- downloads the selected Blender build and project extensions;
- writes `.blender_project/expo_config.toml` for the
  [Expo Manager add-on](/addons/expo-manager/introduction.md);
- configures the disk-backup setting for the selected version-management mode.

Expo Manager creates the configured production and editorial paths when they
are needed; these are not generated up front by the folder initializer.

## Run

```bash
python setup_assistant.py
```

The assistant prompts for the Kitsu login, project, project location,
version-management mode, and Blender branch. It accepts the same values as
command-line options:

| Argument | Description |
| --- | --- |
| `-u`, `--url` | Kitsu server URL |
| `-e`, `--user` | Kitsu username or email |
| `-p`, `--password` | Kitsu password |
| `-r`, `--root` | Parent folder for the new project |
| `-P`, `--platform` | Blender platforms to download: `linux`, `darwin`, and/or `windows` |

```bash
python setup_assistant.py \
  --url http://localhost/api \
  --user admin@example.com \
  --root /mnt/projects \
  --platform linux windows
```

After setup, follow the [Git](git-setup.md) or
[Syncthing](syncthing-setup.md) guide to make the project and shared folders
available to artists, then run the
[Deployment Assistant](deployment_assistant.md) on each workstation.
