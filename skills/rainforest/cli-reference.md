# Rainforest CLI Reference

Complete reference for the `rainforest` CLI tool (v3.6.2).

## Installation

| Method | Command |
|--------|---------|
| Homebrew (macOS) | `brew install rainforestapp/public/rainforest-cli` |
| Chocolatey (Windows) | `choco install rainforest-cli` |
| Docker | `docker pull gcr.io/rf-public-images/rainforest-cli` |
| Binary | Download from [GitHub Releases](https://github.com/rainforestapp/rainforest-cli/releases) |

CLI auto-updates unless `--skip-update` is specified.

## Authentication

| Method | Usage |
|--------|-------|
| Environment variable | `RAINFOREST_API_TOKEN=<token>` |
| CLI flag | `--token <token>` |

Token available at: https://app.rainforestqa.com/settings/integrations

## Global Options

| Option | Description |
|--------|-------------|
| `--token, -t` | API token (alternative to env var) |
| `--skip-update` | Disable automatic CLI updates |
| `--disable-telemetry` | Disable CI/git hosting info sharing |
| `--debug` | Output HTTP request headers for debugging |
| `--help, -h` | Show help |
| `--version, -v` | Print version |

---

## Commands

### `run` / `r` - Run Tests

Execute tests on Rainforest platform.

```
rainforest run [options] [test IDs | all]
```

#### Test Selection Options

| Option | Description |
|--------|-------------|
| `all` | Run all tests |
| `<test_id> ...` | Run specific test IDs |
| `-f, --files <FILES or FOLDERS>` | Run local RFML files only |
| `--tag <TAG>` | Filter by tag (repeatable) |
| `--exclude <FILE>` | Exclude test file from run (repeatable) |
| `--force-execute <FILE>` | Execute despite `execute: false` (repeatable) |
| `--site, --site-id <ID>` | Filter by site ID |
| `--folder, --folder-id, --filter, --filter-id <ID>` | Filter by folder ID |
| `--feature, --feature-id <ID>` | Filter by feature ID |
| `--run-group, --run-group-id <ID>` | Run a specific run group (cannot combine with other filters) |

#### Platform & Environment Options

| Option | Description |
|--------|-------------|
| `--platform, --platforms <PLATFORM>` | Override test platform settings (repeatable) |
| `--environment-id <ID>` | Specify environment (defaults to account default) |
| `--custom-url <URL>` | URL for ephemeral environment (creates temp environment) |
| `--webhook <URL>` | Webhook URL for ephemeral environment |

#### Execution Options

| Option | Description |
|--------|-------------|
| `--execution-method <METHOD>` | `crowd`, `automation`, `automation_and_crowd`, `on_premise` |
| `--crowd` | DEPRECATED: Use `--execution-method` |
| `--conflict <OPTION>` | `cancel` (same env) or `cancel-all` (all runs) |
| `--bg, --background` | Exit immediately after starting run |
| `--fail-fast, --ff` | Return error on first failure |
| `--max-reruns <N>` | Rerun failed tests up to N times |
| `--automation-max-retries <N>` | Retry failed automation tests within same run |

#### Metadata Options

| Option | Description |
|--------|-------------|
| `--description <TEXT>` | Add description to run |
| `--release <ID>` | Associate with release (commit SHA, build ID, etc.) |
| `--branch, --branch-name <NAME>` | Run on specific branch |
| `--git-trigger` | Only trigger if commit contains `@rainforest` + tags |

#### Output Options

| Option | Description |
|--------|-------------|
| `--junit-file <FILE>` | Generate JUnit XML report (foreground only) |
| `--save-run-id <FILE>` | Save created run ID to file |
| `--wait, --reattach <RUN_ID>` | Monitor existing run instead of starting new |

#### Tabular Variable Options

| Option | Description |
|--------|-------------|
| `--import-variable-name <NAME>` | Name of tabular variable to create/update |
| `--import-variable-csv-file <PATH>` | CSV file to upload |
| `--overwrite-variable` | Update existing variable |
| `--single-use` | Mark variable as single-use |

---

### `rerun` / `rr` - Rerun Failed Tests

Rerun failed tests from a previous run. Copies parameters from original run.

```
rainforest rerun [options] [run ID]
```

If no run ID provided, uses `RAINFOREST_RUN_ID` environment variable.

| Option | Description |
|--------|-------------|
| `--conflict <OPTION>` | `cancel` or `cancel-all` |
| `--bg, --background` | Exit immediately after starting |
| `--fail-fast, --ff` | Return error on first failure |
| `--junit-file <FILE>` | Generate JUnit XML report |
| `--max-reruns <N>` | Rerun failed tests up to N times |
| `--rerun-attempt <N>` | Which rerun attempt this is |
| `--save-run-id <FILE>` | Save run ID (default: `.rainforest_run_id`) |

---

### `new` - Create New Test

Create a new RFML test file.

```
rainforest new [options] [name]
```

| Option | Description |
|--------|-------------|
| `--test-folder <PATH>` | Directory for new test (default: `./spec/rainforest/`) |

---

### `validate` - Validate Tests

Validate RFML test syntax. With API token, also validates against server data.

```
rainforest validate [options] [path to RFML file]
```

| Option | Description |
|--------|-------------|
| `--test-folder <PATH>` | Directory to validate (default: `./spec/rainforest/`) |

---

### `upload` - Upload Tests

Upload RFML tests to Rainforest.

```
rainforest upload [options] [path to file]
```

| Option | Description |
|--------|-------------|
| `--test-folder <PATH>` | Directory to upload from (default: `./spec/rainforest/`) |
| `--branch, --branch-name <NAME>` | Upload to specific branch |
| `--synchronous-upload` | Disable concurrent uploads |

---

### `download` / `export` - Download Tests

Download tests from Rainforest as RFML files.

```
rainforest download [options] [test IDs]
```

| Option | Description |
|--------|-------------|
| `--tag <TAG>` | Filter by tag (repeatable) |
| `--site, --site-id <ID>` | Filter by site |
| `--folder, --folder-id, --filter, --filter-id <ID>` | Filter by folder |
| `--feature, --feature-id <ID>` | Filter by feature |
| `--run-group, --run-group-id <ID>` | Filter by run group |
| `--test-folder <PATH>` | Download destination (default: `./spec/rainforest/`) |
| `--flatten-steps` | Extract steps from embedded tests |

---

### `rm` - Remove Test

Delete RFML file locally and from Rainforest.

```
rainforest rm [path to RFML file]
```

---

### `csv-upload` - Upload Tabular Variable

Create or update tabular variable from CSV file.

```
rainforest csv-upload [options] <path to CSV file>
```

| Option | Description |
|--------|-------------|
| `--name, --import-variable-name <NAME>` | Variable name (required) |
| `--overwrite-variable, --overwrite` | Update existing variable |
| `--single-use` | Mark as single-use |
| `--csv-file, --import-variable-csv-file <PATH>` | DEPRECATED: Use positional argument |

---

### `mobile-upload` - Upload Mobile App

Upload mobile app file to Rainforest.

```
rainforest mobile-upload [options] <path to app file>
```

| Option | Description |
|--------|-------------|
| `--site-id <ID>` | Site ID (default: 0) |
| `--environment-id <ID>` | Environment ID (default: 0) |
| `--app-slot <N>` | App slot 1-100 (default: 1) |

---

### `report` - Generate Report

Create JUnit report from completed run.

```
rainforest report [options] [run ID]
```

| Option | Description |
|--------|-------------|
| `--junit-file <PATH>` | Output file path (default: stdout) |

---

### `branch` - Manage Branches

Manage test branches.

```
rainforest branch <subcommand> [branch name]
```

| Subcommand | Description |
|------------|-------------|
| `new <name>` | Create new branch |
| `merge <name>` | Merge branch into main |
| `delete <name>` | Delete branch |

---

### `direct-connect` - Start Tunnel

Start a Direct Connect tunnel session for testing internal environments.

```
rainforest direct-connect [options]
```

| Option | Description |
|--------|-------------|
| `--tunnel-id <ID>` | Direct Connect tunnel ID |

**Notes:**
- Creates secure tunnel to internal network
- DNS not resolved over tunnel (use IP addresses)
- No localhost access (use internal IPs)
- IPv6 not supported
- Beta feature - contact support for access

---

### List Commands

Read-only commands to list account resources.

| Command | Description | Output Columns |
|---------|-------------|----------------|
| `sites` | List available sites | SITE ID, SITE NAME, CATEGORY |
| `environments` | List available environments | ENVIRONMENT ID, ENVIRONMENT NAME |
| `folders` | List available folders | FOLDER ID, FOLDER NAME |
| `filters` | List saved filters | (same as folders) |
| `platforms` | List available platforms | PLATFORM ID, PLATFORM NAME |
| `features` | List available features | FEATURE ID, FEATURE TITLE |
| `run-groups` | List available run groups | RUN GROUP ID, RUN GROUP TITLE |

---

### `update` - Update CLI

Update CLI to latest version.

```
rainforest update
```

---

## Environment Variables

| Variable | Description |
|----------|-------------|
| `RAINFOREST_API_TOKEN` | API authentication token |
| `RAINFOREST_RUN_ID` | Default run ID for `rerun` command |
| `RAINFOREST_TEST_FOLDER` | Default test folder path |

---

## RFML Format

Rainforest Markup Language for defining tests.

### Structure

```
#! <RFML_ID>
# title: <TITLE>
# start_uri: <START_URI>
# type: <test|snippet>
# tags: <TAG1>, <TAG2>
# site_id: <SITE_ID>
# platforms: <PLATFORM1>, <PLATFORM2>
# feature_id: <FEATURE_ID>
# state: <enabled|disabled|draft>
# execute: <true|false>

<ACTION 1>
<QUESTION 1>

# redirect: <true|false>
- <EMBEDDED_TEST_RFML_ID>

<ACTION 2>
<QUESTION 2>
```

### Required Fields

| Field | Description |
|-------|-------------|
| `#! <RFML_ID>` | Unique identifier (UUID or custom like `login_test`) |
| `# title:` | Test name |
| `# start_uri:` | Initial page path |
| `# type:` | `test` (top-level) or `snippet` (embeddable) |
| Action/Question | At least one action-question pair |

### Optional Fields

| Field | Description |
|-------|-------------|
| `# tags:` | Comma-separated tags |
| `# site_id:` | Target site ID |
| `# platforms:` | Comma-separated platform IDs |
| `# feature_id:` | Associated feature ID |
| `# state:` | `enabled`, `disabled`, or `draft` |
| `# execute:` | `true`/`false` - controls `run -f` execution |
| `# redirect:` | `true`/`false` - for embedded tests (default: true) |
| `- <RFML_ID>` | Embed another test's steps |

### Embedded Files

```
Action with screenshot: {{ file.screenshot(./relative/path/to/screenshot.jpg) }}
Response with file: {{ file.download(./relative/path/to/file.txt) }}
```

---

## CI/CD Integration

### CircleCI

- **Orb**: https://circleci.com/developer/orbs/orb/rainforest-qa/rainforest
- Store `RAINFOREST_TOKEN` as environment variable

### GitHub Actions

- **Action**: https://github.com/marketplace/actions/rainforest-qa-github-action

### Git Trigger

Use `--git-trigger` to only run tests when commit message contains `@rainforest` followed by tag references (e.g., `@rainforest #login #checkout`).

---

## Resources

- **GitHub**: https://github.com/rainforestapp/rainforest-cli
- **API Reference**: https://help.rainforestqa.com/reference
- **Help Center**: https://help.rainforestqa.com
- **Support**: help@rainforestqa.com
