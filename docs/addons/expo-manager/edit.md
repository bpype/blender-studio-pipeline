# Editing

The editing task maps to the [Edit entity on Kitsu](https://kitsu.cg-wire.com/guides/review-publishing/manage-edits/).

The `patterns.Edit` section defines Edit file and export paths; see [Pattern Tokens](configuration.md#pattern-tokens).

## Metadata Strips
Expo's sequence editor tools are built around a relationship between sequence strips and Shots on Kitsu. This relationship is defined by the metadata strip, a special strip in your sequence editor that represents a Shot and its frame range on your Kitsu server.

The metadata strip holds the Shot's timing separately from its content. A Shot can therefore be assembled from several media elements while one metadata strip represents its full range in the Edit. Keep the content and metadata timings in sync when editing.

![Metadata Strips](/media/addons/expo_manager/edit_metadata_strips.jpg)

You can create new Shots from media in your timeline (such as a storyboard) or link media to existing Shots; see [Create Shots](#create-shots).

## Create Shots
To create new Shots on the Kitsu server, import media into your timeline and use the `Create Shots` operator. It creates a Shot on your Kitsu server using the name and timing of each selected media strip, then creates a metadata strip for each Shot.

Choose the Sequence the new Shots belong to. For one selected strip, the dialog lets you change the Shot name and choose whether to create the project's default Shot Tasks. For multiple strips, select the Sequence first; the operator uses the strip names and skips Shots that already exist in that Sequence.

Use `Link Shots by Name` to link existing media strips to Shots by their strip names. If several strips are selected, Expo matches each strip to a Shot in the selected Sequence.

![Create Shots Panel](/media/addons/expo_manager/edit_create_shots.jpg)


### Bulk Rename
Before creating Shots, ensure that each strip has an accurate name. Use the Bulk Rename operator to rename selected strips according to the pattern set in the panel. The Sequence number can be used as a variable in the pattern.

![Bulk Rename Panel](/media/addons/expo_manager/edit_bulk_rename.jpg)

Enable Advanced mode with the screwdriver/wrench icon next to the counter value to access additional settings. You can adjust the number of counter digits, the increment, and the pattern used to generate Shot names. The supported wildcards are `<Sequence>`, `<Sequence_number>`, and `<Counter>`.


## Shot Status
The Shot Status panel shows information for the active linked Shot.

When a metadata or linked publish strip is active, the panel shows the associated metadata strip name, Sequence, Shot, description, Edit range, 3D range, and duration. The unlink button disconnects the Shot. The show-strip button selects the associated metadata strip.

![Shot Status Panel](/media/addons/expo_manager/edit_shot_status.jpg)

### Select & Frame Strip

Use the selection icon next to the metastrip name, to select and frame this strip.

### Unlink Metadata Strip

Use the "open chain link icon" next to the metastrip name, to remove the association between this strip and the Kitsu server.

## Sync Shots
The Sync Shots panel manages timing synchronization between your editing session and Kitsu server.

The `Push` and `Pull` buttons include the number of associated linked Shots selected when linked content or metadata strips are selected. Mixed selections count each associated Shot only once. If the selection does not resolve to linked metadata, the buttons apply to all linked Shots.

![Sync Shots Panel](/media/addons/expo_manager/edit_sync_shots.jpg)

### Push
The `Push` operator sends the frame ranges of the associated selected Shots to Kitsu. If no associated linked Shot is selected, it pushes the ranges for all linked metadata strips. Shot files use this timing when synchronizing their [frame range](shot.md#frame-range).

### Pull
The `Pull` operator updates metadata strips to match Shot timing on Kitsu. When associated linked strips are selected, it updates those Shots. Otherwise, it reconciles all Shots in the project (or the current Episode in a TV project): it updates existing strips, creates missing strips when their time ranges are free on the metadata channel, and removes orphaned metadata strips from that channel.

::: warning
Pull can change metadata-strip timing and, when no linked Shot strips are selected, remove orphaned strips. Push your intended Edit changes first, and check the chosen metadata channel before pulling.
:::

## Shot Publishes
The Shot Publishes panel groups publish import, creation, version, and status controls.

![Shot Publishes Panel](/media/addons/expo_manager/edit_shot_publishes.jpg)

### Media Versions
When a movie strip is active, the panel shows its source filepath and provides previous, next, and latest version buttons. Use `Check Publish Versions` to resolve the selected movie or image strips to their Shot Tasks and mark movie strips with a newer published version. Outdated strips receive a red line, and their Task Types are highlighted in the Task Types subpanel.

Use `Clear Outdated Flags` to clear the indicators for the selected strips.

### Import
The `Import Preview` and `Import Frames` buttons act on associated linked Shots selected in the timeline. Their labels include the number of unique associated Shots, or `All` when no associated linked Shot is selected.

![Shot Publishes Panel Import](/media/addons/expo_manager/edit_shot_publishes_import.jpg)


Both operators open a dialog for the Task Type and target channel. They find published files using the configured project paths. Import Frames also offers the rendered image file type.

### Create
The Create subpanel creates publishes from linked metadata strips.

![Shot Publishes Panel Create](/media/addons/expo_manager/edit_shot_publishes_create.jpg)


- **Publish Thumbnail** renders and uploads a still image for each associated linked Shot and Task Type.
- **Publish Preview** renders and uploads a preview movie for each associated linked Shot and Task Type.

### Task Types

![Shot Publishes Panel Task Types](/media/addons/expo_manager/edit_shot_publishes_task_types.jpg)

The Task Types subpanel lists the Task Types represented by imported publish media for the active Shot. It shows the number of imported strips for each Task Type and highlights Task Types with outdated publish indicators.

## Export & Publish
Create a Publish for your Edit Task on Kitsu directly from your blend file. This creates a [Publish revision and comment](https://kitsu.cg-wire.com/guides/review-publishing/publish/#publish-a-preview-as-a-version) on the specified Kitsu Task. If publishing backups are enabled, this also creates a [backup version](backups.md).

The Edit's [file patterns](configuration.md#file-patterns) determine the export's `publish_dir` and `publish_file`. A folder button next to the Export & Publish operator opens `publish_dir` once it exists.

![Edit Export Publish](/media/addons/expo_manager/edit_publish.jpg)

- **Task Type**: The Edit file maps only to the Edit entity. When publishing, you can select the Task Type for the Publish.
- **Version**: Every Publish creates a new version by default. If `publish_overwrite` is enabled in the [project configuration](configuration.md#configuration-values), a Version dropdown lets you overwrite an existing version instead of creating a new one. The replacement media is uploaded as a new comment under that version number; the comment(s) that previously held that version keep their original text and date but have their media removed.
- **Status**: Set your Task's status (Done, WIP, Retake, etc.), which will appear in the comment alongside your Edit revision.
- **Comment**: Add details to accompany your Publish.
- **Thumbnail Frame**: Select which frame (within the render frame of your timeline) to use as a thumbnail. Uses the current frame by default.
