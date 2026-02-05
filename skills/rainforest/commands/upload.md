# rainforest upload

Uploads local RFML test files to the Rainforest QA platform.

## Purpose

Synchronizes local RFML test definitions with the Rainforest server. Creates new tests or updates existing tests based on their RFML ID. This is the primary command for pushing local test changes to Rainforest.

## When to Use

- After creating new tests locally with `rainforest new`
- After editing existing RFML files to push changes
- In CI/CD pipelines to deploy test changes automatically
- After resolving validation errors to retry the upload

## Single File vs Directory

**Single file upload:**
```
rainforest upload /path/to/test.rfml
```
Uploads only the specified file. Validates the file before uploading.

**Directory upload:**
```
rainforest upload
```
Uploads all `.rfml` files from `--test-folder` (default: `./spec/rainforest/`). Performs full validation including cross-file checks before uploading any files.

## Flags

| Flag | Default | Description |
|------|---------|-------------|
| `--test-folder` | `./spec/rainforest/` | Directory to scan for RFML files |
| `--branch` | (none) | Upload to a specific branch instead of Main |
| `--synchronous-upload` | `false` | Disable concurrent uploads; upload one file at a time |
| `--token`, `-t` | (env: `RAINFOREST_API_TOKEN`) | API authentication token |

## Branch Uploads

Use `--branch` to upload tests to a feature branch instead of Main:

```
rainforest upload --branch my-feature-branch
```

Branch uploads are useful for:
- Testing changes in isolation before merging to Main
- Reviewing test modifications before they affect production test runs
- Feature branch workflows where test changes accompany code changes

The branch must exist on Rainforest before uploading. Create branches with `rainforest branch new branch-name` or via the web UI.

Changes uploaded to a branch do not affect Main until the branch is merged.

## Synchronous vs Concurrent Upload

By default, the CLI uploads up to 4 files concurrently for faster batch uploads.

Use `--synchronous-upload` to upload one file at a time:
- When debugging upload issues to isolate failures
- When experiencing rate limiting or API errors
- When upload order matters for logging or tracking

Concurrent upload is faster for large batches. Synchronous upload provides clearer error attribution.

## Validation Before Upload

The `upload` command validates all files before uploading:

**Single file:** Validates syntax only (same as `rainforest validate /path/to/file.rfml`).

**Directory:** Validates all files including cross-file checks:
- RFML ID uniqueness
- Embedded test reference validity
- Circular dependency detection

If validation fails, no files are uploaded. Fix validation errors and retry.

Validation uses the API token to check embedded test references against both local files and tests already on the server.

## New vs Existing Tests

The CLI determines whether to create or update based on the RFML ID:

**New test (RFML ID not found on server):**
1. Creates an empty test with the RFML ID and title
2. Refreshes the test ID mapping
3. Updates the test with full content (steps, metadata)

**Existing test (RFML ID found on server):**
1. Retrieves the test's numeric ID from the server
2. Updates the test with the local file content

The RFML ID is the unique identifier. Changing an RFML ID creates a new test rather than updating the existing one.

## Embedded Files

Tests containing embedded screenshots (`{{ file.screenshot(...) }}`) or file downloads (`{{ file.download(...) }}`) are processed before upload. The CLI:
1. Parses file references from the RFML
2. Uploads the referenced files to Rainforest
3. Replaces local paths with server URLs in the uploaded test

Embedded file paths must be relative to the RFML file location.

## CI/CD Integration

For CI/CD pipelines, upload tests after validation passes:

```yaml
steps:
  - run: rainforest validate
  - run: rainforest upload
```

Set `RAINFOREST_API_TOKEN` as an environment variable rather than passing `--token` on the command line.

For branch-based workflows, upload to a feature branch matching your code branch:

```yaml
steps:
  - run: rainforest upload --branch $BRANCH_NAME
```

After merging code, merge the test branch via `rainforest branch merge branch-name` or the web UI.

## Error Handling

| Error | Cause |
|-------|-------|
| Validation failed | RFML syntax error, duplicate RFML ID, or invalid embedded reference |
| Unable to map RFML ID to primary ID | Internal error after creating test; should not occur |
| API errors (401, 403) | Invalid or missing API token |
| API errors (404) | Branch does not exist (when using `--branch`) |

On error, fix the issue and re-run the upload command. Partial uploads may occur if errors happen during the update phase after validation passes.
