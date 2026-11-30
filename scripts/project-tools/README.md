# Project Tools

This is a collection of scripts to help creating and maintaining a movie production folder skeleton.

These are meant to help with getting smaller Blender productions up and running with the only requirement
of having a shared network folder available to all participants.
This shared folder can be read-only as it is used to ensure that all participants has the same Blender
version and add-ons.

Use the assistant scripts to create a project and prepare artist workstations.
The scripts below can also be used to maintain a project manually.

**NOTE:** Run `setup_assistant.py` and `init_project_folder_structure.py` from the project-tools package. Run the other scripts from the generated project folder.

## setup_assistant.py

The Setup Assistant connects to Kitsu, creates the base project folders,
downloads Blender and the project extensions, and creates
`.blender_project/expo_config.toml` for Expo Manager.

Download and unpack the [project-tools release](https://projects.blender.org/studio/blender-studio-tools/releases/download/project-tools/project-tools.zip),
then run the assistant from the unpacked folder:

```bash
python setup_assistant.py
```

Follow the prompts to select a Kitsu project, project location, version control
mode, and Blender branch. Run `python setup_assistant.py --help` for optional
command-line arguments. See the [Setup Assistant guide](https://studio.blender.org/tools/studio-setup/setup_assistant) for details.

## deployment_assistant.py

After making the project folder and shared artifacts available on an artist's
workstation, run the Deployment Assistant from the project's `tools` folder:

```bash
python deployment_assistant.py
```

It prepares the local Blender and extensions, enables Expo Manager, sets the
project path, and saves Blender preferences. On Linux it also creates a
desktop shortcut. See the [Deployment Assistant guide](https://studio.blender.org/tools/studio-setup/deployment_assistant) for details.

## init_project_folder_structure.py

This script will initialize the folder structure skeleton.
To run it successfully, you need to specify the target folder.

Here is how you would create a folder skeleton in the temporary files folder on your Linux system:
```
./init_project_folder_structure.py /tmp/my_project
```

The initializer creates the following base project folders:
- `local` This is where the local copy of Blender and the add-ons will be installed.
- `shared` This is the folder that should be shared over the network. (By using Syncthing, NFS shares, Samba, Dropbox, etc)
- `project_files` This the folder where the `.blend` production files, images, and videos will live.
- `tools` This is were all helper scripts to manage and run the project lives.

Production and editorial subfolders are created by Expo Manager from the
project configuration when needed.

The `tools` folder will contain all scripts listed here.
From this point on, all scripts are to be run from within the `tools` folder

## consistency_check.py

This script will check that the folder structure were created correctly.
Run it while in the created `tools` folder with `./consistency_check.py`.

## update_blender.py

This script will fetch the latest Blender download from https://builder.blender.org/download/
You can specify the branch to fetch by editing the `BLENDER_BRANCH` variable in the script file.
Filter specific builds types when not on the main branch by editing the `VALID_RISK_ID` variable in the script file.

The Blender download for Linux, Mac, and Windows will be downloaded into the `shared/artifacts/blender` folder.
It will keep up to 10 previous downloaded versions for backup.

It is also possible to manually download Blender with their shasums and put then into this folder.
Note that only one version for each platform should exist at the same this in this folder if you do so.

## update_extensions.py

This is a script to fetch add-on .zip files and put them into `shared/artifacts/extensions` folder.

As with the `update_blender.py` script, it is possible to manually download the zip files and their shasums and put them in the `extensions` folder.

To specify which add-ons to download, edit the script file and use the `download_file` function.

## run_blender.py

This script will take the correct blender version for your operating system from `shared/artifacts/blender` and extract it to the `local` directory. Along with any add-ons in the `shared/artifacts/extensions` folder.

It will finally launch the extracted Blender.

Note that the script will only update the files in the `local` directory if the installed files differs from the ones hosted in the `shared` directory.

If they match, it will simply launch Blender.

## rollback_blender.py

If the `update_blender.py` script was used to download the Blender archive files, then you can use `rollback_blender.py` to switch the "current" version hosted in `shared/artifacts/blender` to one the older downloads.

This is intended to be used to rollback to an older version in case of bugs in newer downloaded versions.

## install_desktop_file.sh

This is a Linux only script file.

It installs a `.desktop` entry for the current user so they can easily launch `run_blender.py` from their application launcher.
