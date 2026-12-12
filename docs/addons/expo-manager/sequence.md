# Sequence
The Sequence Task maps to the [Sequence entity on Kitsu](https://kitsu.cg-wire.com/guides/production/manage-shots/#managing-sequences).

The `patterns.Sequence` section defines Sequence file and Publish paths; see [Pattern Tokens](configuration.md#pattern-tokens). See [Sequence Building](file_builder.md#sequence-building) for how Sequence files map to a Task Type and how to set up templates.

## New Sequence
1. Create a Sequence on Kitsu, following the [Editing](edit.md#create-shots) workflow or creating it manually on your Kitsu server.
2. Use `Expo > New Sequence` at the top of Blender to create a new Sequence file. Each Sequence file is associated with a Sequence and Task Type.
3. Use `Expo > Open Sequence` to open an existing Sequence file.

## Publish
Create a Publish for the Sequence Task on Kitsu directly from your blend file, available from the Publish panel in the 3D Viewport and Sequence Editor. This creates a [Publish revision and comment](https://kitsu.cg-wire.com/guides/review-publishing/publish/#publish-a-preview-as-a-version) on the specified Kitsu Task. If publishing backups are enabled, this also creates a [backup version](backups.md).

A folder button next to the Publish operator opens the Sequence Task's `publish_dir` once it exists.

![Sequence Publish](/media/addons/expo_manager/sequence_publish.jpg)

- **Task Type**: The sequence file's context determines its Task Type.
- **Version**: Every Publish creates a new version by default. If `publish_overwrite` is enabled in the [project configuration](configuration.md#configuration-values), a Version dropdown lets you overwrite an existing version instead of creating a new one. The replacement media is uploaded as a new comment under that version number; the comment(s) that previously held that version keep their original text and date but have their media removed.
- **Status**: Set your Task's status (Done, WIP, Retake, etc.), which will appear in the comment alongside your Publish revision.
- **Comment**: Add details to accompany your Publish.
- **Use VSE**: Render the Sequence Editor's strips instead of the active 3D scene. Disabled by default.
- **Render Mode**: Choose either *Scene* or *Viewport* rendering of the active 3D scene. Disabled while **Use VSE** is enabled.
