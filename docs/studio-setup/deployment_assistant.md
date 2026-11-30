# Deployment Assistant

Run `deployment_assistant.py` on each artist workstation after the project has
been created and its shared folders are available. It:

- installs the project's Blender and extensions locally;
- enables Expo Manager and points it at the project root;
- saves the project-specific Blender preferences;
- creates a desktop shortcut on Linux.

## Run

- **Linux/Mac:**
  ```bash
  cd ~/data/your_project_name/tools
  ./deployment_assistant.py
  ```
- **Windows:**
  ```bash
  cd %HOMEPATH%\data\your_project_name\tools
  python deployment_assistant.py
  ```

Expo Manager reads the `.blender_project/expo_config.toml` created by the
[Setup Assistant](setup_assistant.md). Artists can then launch Blender and
login to Kitsu session from the add-on.

On Windows and macOS, see the
[Project Blender](/tools/scripts/project-tools/project-blender.md#create-shortcut)
guide to create a launcher manually.
