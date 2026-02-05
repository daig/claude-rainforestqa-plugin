# rainforest new

Creates a new RFML test file with proper structure and unique identifier.

## Purpose

Generates a skeleton RFML (Rainforest Markup Language) test file with all required fields pre-populated. The file is ready for customization with actual test steps.

## When to Use

- Starting a new test from scratch
- Creating tests locally before uploading to Rainforest
- Bootstrapping test files with correct RFML structure

## Syntax

```
rainforest new [name]
```

| Argument | Description |
|----------|-------------|
| `name` | Optional test title or filename. Defaults to "Unnamed Test" |

## Options

| Option | Description | Default |
|--------|-------------|---------|
| `--test-folder <PATH>` | Directory where the file is created | `./spec/rainforest/` |

The `--test-folder` option can also be set via the `RAINFOREST_TEST_FOLDER` environment variable.

## Generated File Structure

The command creates an RFML file containing:

| Field | Generated Value |
|-------|-----------------|
| `#!` (RFML ID) | UUID v4 (globally unique) |
| `# title:` | Provided name or "Unnamed Test" |
| `# start_uri:` | `/` |
| `# type:` | `test` |
| Steps | Two placeholder action-question pairs |

The generated file includes placeholder steps that must be replaced with actual test instructions:
- "This is a step action." / "This is a step question?"
- "This is another step action." / "This is another step question?"

## RFML ID Generation

The CLI generates a UUID v4 as the RFML ID. This ID:

- Must be unique across all tests in your account
- Can be changed to a human-readable identifier (e.g., `login_test`)
- Is used when embedding this test in other tests
- Must remain stable after the test is uploaded to Rainforest

## Test Folder Configuration

The target directory is determined by (in priority order):

1. `--test-folder` command line option
2. `RAINFOREST_TEST_FOLDER` environment variable
3. Default: `./spec/rainforest/`

If the directory does not exist, it is created automatically.

## File Naming

| Input | Generated Filename |
|-------|-------------------|
| No argument | `Unnamed Test.rfml` |
| `"My Test"` | `My Test.rfml` |
| `"My Test.rfml"` | `My Test.rfml` |

If a file with the same name exists, a numeric suffix is appended (e.g., `My Test (1).rfml`).

## Test vs Snippet

The `new` command always creates tests with `type: test`. The `type` field determines how the test can be used:

| Type | Purpose | Direct Execution |
|------|---------|------------------|
| `test` | Standalone test cases | Yes |
| `snippet` | Reusable step sequences embedded in other tests | No (via `- <rfml_id>` only) |

To create a snippet, generate the file with `new`, then manually change `# type: test` to `# type: snippet`.

**Key distinction**: Tests are executed directly. Snippets exist solely to be embedded in other tests via the `- <rfml_id>` directive and should have `# execute: false` set.

## Next Steps

After creating the file:

1. **Edit** - Replace placeholder steps with actual test instructions
2. **Validate** - Run `rainforest validate` to check syntax
3. **Upload** - Run `rainforest upload` to push to Rainforest

## Related Commands

- `validate` - Check RFML syntax and embedded test references
- `upload` - Push tests to Rainforest
- `rm` - Delete test locally and remotely
