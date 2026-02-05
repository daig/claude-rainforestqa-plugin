# rainforest download

Downloads tests from Rainforest QA as RFML (Rainforest Markup Language) files for local storage and editing.

## Purpose

Retrieves test definitions from the Rainforest platform and saves them as `.rfml` files locally. This enables version control, local editing, backup, and offline access to test definitions.

## When to Use

- **Initial setup**: Download existing tests when starting to use the CLI workflow
- **Team synchronization**: Pull tests created or modified by teammates in the web UI
- **Backup**: Create local copies of test definitions
- **Local editing workflow**: Download tests to edit RFML files directly, then upload changes

## Filtering Options

Use filtering flags to download a subset of tests instead of all tests.

| Flag | Description |
|------|-------------|
| `--tag TAG` | Filter by tag. Use multiple times for multiple tags. |
| `--site-id ID` | Filter by site. Use `rainforest sites` to list IDs. |
| `--folder-id ID` | Filter by smart folder. Use `rainforest folders` to list IDs. |
| `--feature-id ID` | Filter by feature. Use `rainforest features` to list IDs. |
| `--run-group-id ID` | Filter by run group. Use `rainforest run-groups` to list IDs. |

Multiple filters are combined (AND logic). When filtering by tag, all specified tags must be present.

## Test Folder

Downloaded files are saved to `./spec/rainforest/` by default.

| Flag | Description |
|------|-------------|
| `--test-folder PATH` | Custom directory for downloaded files |

The directory is created automatically if it does not exist. Can also be set via `RAINFOREST_TEST_FOLDER` environment variable.

## File Naming

Files are named using the pattern: `{PADDED_TEST_ID}_{SANITIZED_TITLE}.rfml`

The test ID is zero-padded to 10 digits. The title is lowercased, truncated to 30 characters, and non-alphanumeric characters are replaced with underscores.

## Overwrite Behavior

Downloaded files overwrite existing files with the same name without prompting. The CLI does not delete local files that no longer exist on the server.

## Download by ID

Download specific tests by providing their numeric IDs as arguments:

```
rainforest download 12345 67890
```

When IDs are provided, filtering flags are ignored. IDs must be numeric test IDs from the Rainforest dashboard (not RFML IDs).

## Flatten Steps

| Flag | Description |
|------|-------------|
| `--flatten-steps` | Extract steps from embedded tests inline |

By default, embedded tests are written as references using their RFML ID (`- embedded_test_rfml_id`). With `--flatten-steps`, the actual steps from embedded tests are extracted and written directly into the parent test file.

Use `--flatten-steps` when you need a self-contained test file with all steps visible, or when you want to see the complete test flow without following embedded references.

Without `--flatten-steps`, embedded tests remain as references, preserving the modular test structure and reducing duplication.

## Embedded Tests

When downloading without `--flatten-steps`:
- Embedded tests appear as `- {RFML_ID}` in the downloaded file
- The CLI maps numeric test IDs to their corresponding RFML IDs
- Referenced embedded tests are not automatically downloaded; download them separately if needed

The RFML ID lookup requires API access to map between numeric IDs and RFML IDs.

## Unsupported Tests

Tests using certain features (indicated by `has_wisp: true`) cannot be downloaded and will cause the command to fail with an error identifying the unsupported test.
