# rainforest validate

Validates RFML test syntax and structure before uploading to Rainforest.

## Purpose

The `validate` command checks RFML files for syntax errors, structural issues, and cross-file consistency problems. It catches errors locally before they cause upload failures.

## When to Use

- Before running `rainforest upload` to catch errors early
- In CI/CD pipelines as a pre-upload gate
- After editing RFML files to verify changes
- When troubleshooting failed uploads

## Local vs Server Validation

**Without API token (local-only):**
- RFML syntax validation
- RFML ID uniqueness within local files
- Circular dependency detection between local tests
- Embedded test references checked only against local files

**With API token (`--token` or `RAINFOREST_API_TOKEN`):**
- All local checks plus server-side validation
- Embedded test references validated against tests on the Rainforest server
- Catches references to tests that exist on the server but not locally

## What Gets Validated

**Syntax checks:**
- Required fields present (RFML ID, title)
- Valid field formats (site_id, feature_id as integers; boolean fields; priority values)
- Step structure (action followed by question with `?`, empty line separators)
- File extension is `.rfml`

**Cross-file checks (directory mode only):**
- RFML ID uniqueness across all files
- Embedded test references resolve to valid RFML IDs
- Circular dependencies between tests (uses Tarjan's algorithm)

## Error Messages

| Error | Meaning |
|-------|---------|
| `RFML ID is required` | File missing `#!` line with unique identifier |
| `Title is required` | File missing `# title:` field |
| `Only one RFML ID may be specified` | Multiple `#!` lines in same file |
| `duplicate RFML id X, also found in: Y` | Same RFML ID used in multiple files |
| `step N - embeddedTest RFML id X not found` | Referenced test does not exist |
| `Found circular dependencies between: [X, Y]` | Tests embed each other in a cycle |
| `Each step must contain a question, with a ?` | Step response line missing question mark |
| `Steps must be separated with empty lines` | Missing blank line between steps |
| `Site ID must be a valid integer` | Non-numeric `# site_id:` value |
| `Feature ID must be a valid integer` | Non-numeric `# feature_id:` value |
| `Redirect value must be a valid boolean` | Invalid `# redirect:` value |
| `Execute value must be a valid boolean` | Invalid `# execute:` value |
| `Priority value must be one of '', P1, P2, P3` | Invalid `# priority:` value |
| `RFML files should have .rfml extension` | File path does not end in `.rfml` |

## Single File vs Directory

**Single file validation:**
```
rainforest validate /path/to/test.rfml
```
Validates only RFML syntax. Does not check embedded test references or duplicates.

**Directory validation:**
```
rainforest validate
```
Validates all `.rfml` files in `--test-folder` (default: `./spec/rainforest/`). Performs full validation including cross-file checks.

## Flags

| Flag | Default | Description |
|------|---------|-------------|
| `--test-folder` | `./spec/rainforest/` | Directory to scan for RFML files |
| `--token`, `-t` | (env: `RAINFOREST_API_TOKEN`) | Enable server-side validation |

## CI/CD Integration

Run validation as a gate before upload to fail builds early:

```yaml
# Example CI step
- run: rainforest validate
- run: rainforest upload
```

The command exits with code 1 on validation failure, making it suitable for CI pipeline gates.

For server-side validation in CI, set `RAINFOREST_API_TOKEN` as an environment variable rather than passing `--token` on the command line.
