# rainforest run

## Purpose

Executes Rainforest QA tests from the command line. This is the primary command for running automated browser tests, whether against a single test, a group of tests, or your entire test suite. The command starts a run on the Rainforest platform and optionally monitors it until completion.

## When to Use

- **CI/CD pipelines**: Running tests as part of deployment validation
- **Pre-deployment checks**: Validating staging environments before production promotion
- **Regression testing**: Running tagged test suites after code changes
- **Ephemeral environment testing**: Testing against temporary preview/review environments using `--custom-url`
- **Local RFML validation**: Running tests defined in local RFML files before pushing to Rainforest

## When NOT to Use

- **Rerunning failed tests**: Use `rainforest rerun <run_id>` instead - it preserves the original run's configuration
- **Downloading/uploading tests**: Use `rainforest download` or `rainforest upload`
- **Generating reports from past runs**: Use `rainforest report <run_id> --junit-file`
- **When you need interactive test editing**: Use the Rainforest web UI

## Key Options Explained

### Test Selection

| Option | Purpose |
|--------|---------|
| `all` | Run all tests in your account |
| `<test_id> [test_id...]` | Run specific tests by ID (comma-separated or space-separated) |
| `--run-group ID` | Run a preconfigured run group (uses the group's saved configuration for environment, platforms, execution method) |
| `--tag TAG` | Filter by tag (repeatable; comma-separated values also work) |
| `--folder ID` | Filter by smart folder |
| `--feature ID` | Filter by feature |
| `--site ID` | Filter by site |
| `-f FILES/FOLDERS` | Run local RFML files only (cannot combine with other filters except `--tag`) |

### Run Configuration

| Option | Purpose |
|--------|---------|
| `--environment-id ID` | Target environment (defaults to your account's default) |
| `--platform PLATFORM` | Override test-level platform settings (repeatable for multiple platforms) |
| `--execution-method METHOD` | How tests are executed (see Execution Methods below) |
| `--branch NAME` | Run tests on a specific branch |
| `--description TEXT` | Add description for identification in UI |
| `--release ID` | Associate run with a release (commit SHA, build ID, etc.) |

### Behavior Control

| Option | Purpose |
|--------|---------|
| `--bg` | Start run and exit immediately without waiting for results |
| `--fail-fast` | Return error code on first failure (run continues, but CLI exits early) |
| `--conflict cancel` | Cancel any in-progress runs in the same environment before starting |
| `--conflict cancel-all` | Cancel all in-progress runs before starting |
| `--wait RUN_ID` | Monitor an existing run instead of starting a new one |
| `--max-reruns N` | Automatically rerun failed tests up to N times before reporting failure |
| `--automation-max-retries N` | Retry failed tests within the same run up to N times |

### Output and Reporting

| Option | Purpose |
|--------|---------|
| `--junit-file PATH` | Generate JUnit XML report (requires foreground mode) |
| `--save-run-id PATH` | Save the run ID to a file (useful for subsequent `rerun` commands) |

## Execution Methods

| Method | Description | Use Case |
|--------|-------------|----------|
| `automation` | Automated browser testing via virtual machines | Fast feedback, CI pipelines, regression testing |
| `crowd` | Human testers from Rainforest's Tester Community | Exploratory testing, complex visual validation |
| `automation_and_crowd` | Automation first, crowd for failures | Balance of speed and human verification |
| `on_premise` | Your own on-premises testing team | When tests require internal network access |

**Important**: The default execution method varies by account. If you want automation, always specify `--execution-method automation` explicitly.

## Filtering Tests

### Combining Filters
Most filters can be combined. When multiple filters are specified, tests must match ALL criteria (AND logic).

### Tag Filtering
- Multiple `--tag` flags: `--tag checkout --tag critical` (AND logic - must have both tags)
- Comma-separated: `--tag checkout,critical` (same as above)

### Run Group Behavior
When using `--run-group`:
- The run group's saved configuration is used (environment, platforms, execution method, location)
- Cannot be combined with other test filtering options (`--tag`, `--folder`, `--site`, `--feature`, test IDs)
- Other flags like `--conflict`, `--bg`, `--fail-fast` still apply

### Local RFML Files (`-f`)
When using `-f`:
- Only the specified files/folders are considered
- `--tag` filters within those local files
- `--exclude FILE` skips specific files
- `--force-execute FILE` runs files marked with `execute: false`
- Cannot use `--folder`, `--feature`, `--run-group`, or `--site`

## CI/CD Usage

### Essential Flags for CI

| Flag | Why It Matters |
|------|----------------|
| `--fail-fast` | Fail the build quickly on first test failure instead of waiting for full completion |
| `--junit-file results.xml` | Generate test reports for CI systems (Jenkins, CircleCI, etc.) |
| `--conflict cancel` | Prevent queue buildup from rapid commits |
| `--description "Build $BUILD_ID"` | Track which build triggered which run |
| `--release $GIT_SHA` | Associate runs with specific commits |

### Background vs Foreground

**Foreground (default)**:
- CLI waits for run completion
- Returns exit code based on run result
- Required for `--junit-file` and `--fail-fast`
- Use for: deployment gates, blocking CI steps

**Background (`--bg`)**:
- CLI exits immediately after run starts
- Always returns exit code 0 (if run started successfully)
- Use for: fire-and-forget runs, when another system monitors results

### Git Trigger Mode
`--git-trigger` only starts a run if the last commit message contains `@rainforest` followed by tag names:
- Commit: "Fix checkout @rainforest #checkout #payments"
- Effect: Runs tests tagged `checkout` and `payments`
- If no `@rainforest` found: exits 0 without starting a run

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Run passed (or `--bg` used and run started successfully) |
| 1 | Run failed, error occurred, or invalid arguments |

With `--fail-fast`: Exit code 1 is returned as soon as the first test fails, even though the run continues.

With `--max-reruns`: Exit code 1 only after all reruns have been exhausted and tests still fail.

## Common Pitfalls

### Forgetting `--execution-method automation`
Some accounts default to crowd execution. Always specify `--execution-method automation` in CI if you want automated testing.

### Using `--bg` with `--junit-file`
JUnit reports require the CLI to wait for run completion. Using `--bg` means no report will be generated.

### Using `--max-reruns` with `--fail-fast` or `--bg`
These are mutually exclusive. The CLI must wait for completion to know which tests need rerunning.

### Run Group Filter Conflicts
`--run-group` cannot be combined with `--tag`, `--folder`, `--site`, `--feature`, or test IDs. The run group defines what tests to run.

### Local RFML Missing Dependencies
When using `-f`, all embedded tests must be included in the specified files/folders. If test A embeds test B, both must be in the file list.

### Ephemeral URL Without Environment
`--custom-url` creates a temporary environment. Do not also specify `--environment-id` unless you want to override this behavior.

### API Token Not Set
Ensure `RAINFOREST_API_TOKEN` is set as an environment variable or pass `--token`. In CI, always use environment variables/secrets rather than hardcoding tokens.
