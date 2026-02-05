# Rerun Command Reference

The `rerun` command (alias: `rr`) reruns only the failed tests from a previous Rainforest run.

```
rainforest rerun [options] [run ID]
```

## Purpose

Creates a new run containing only the tests that failed in the original run. All configuration parameters from the original run are automatically inherited, ensuring the rerun executes under identical conditions.

## When to Use

- **Transient failures**: Infrastructure issues, network timeouts, or temporary service unavailability caused test failures
- **Flaky tests**: Tests failed due to timing issues or race conditions that may pass on retry
- **Environment stabilization**: The test environment was unstable during the initial run but has since recovered
- **Partial verification**: You only need to verify the previously failing tests, not the entire suite
- **CI recovery**: A pipeline failed and you want to retry only the failures without re-running passing tests

## When NOT to Use

- **All tests passed**: The rerun command only includes failed tests; if none failed, it has nothing to run
- **Configuration changes needed**: Reruns inherit all settings; if you need different platforms, environment, or execution method, start a fresh run
- **Code changes made**: If you fixed bugs between runs, a fresh run ensures all tests execute against the new code
- **Different test selection**: You cannot add tests, filter by tags, or change which tests run in a rerun
- **Run group reruns**: Cannot specify a run group; rerun works with the exact tests from the original run

## Parameter Inheritance

The following parameters are automatically copied from the original run and **cannot be overridden**:

| Parameter | Description |
|-----------|-------------|
| `environment_id` | Target environment |
| `execution_method` | crowd, automation, automation_and_crowd, or on_premise |
| `browsers` / `platforms` | Target platforms |
| `description` | Run description |
| `release` | Associated release ID |
| `site_id` | Target site |
| `smart_folder_id` | Folder filter |
| `feature_id` | Feature filter |
| `run_group_id` | Associated run group |
| `branch_id` | Target branch |
| `tags` | Test tags |
| `tests` / `rfml_ids` | Test identifiers |

Attempting to specify any of these parameters to the rerun command results in an error.

## Options

| Option | Description |
|--------|-------------|
| `--conflict <OPTION>` | Handle concurrent runs: `cancel` (same environment) or `cancel-all` (all runs) |
| `--bg, --background` | Exit immediately after starting the rerun |
| `--fail-fast, --ff` | Return error on first failure (incompatible with `--max-reruns`) |
| `--junit-file <FILE>` | Generate JUnit XML report |
| `--max-reruns <N>` | Automatically rerun up to N times if failures persist (incompatible with `--fail-fast` and `--bg`) |
| `--rerun-attempt <N>` | Internal: tracks which rerun attempt (used by `--max-reruns`) |
| `--save-run-id <FILE>` | Save the new run's ID to file (default: `.rainforest_run_id`) |

## RAINFOREST_RUN_ID Environment Variable

The run ID argument is optional. If omitted, the CLI reads from the `RAINFOREST_RUN_ID` environment variable.

This enables workflows where:
1. A `run` command saves its ID using `--save-run-id`
2. A subsequent step sets `RAINFOREST_RUN_ID` from that file
3. The `rerun` command executes without explicitly passing the ID

The lookup order:
1. Command line argument (if provided)
2. `RAINFOREST_RUN_ID` environment variable
3. Error if neither is available

## CI/CD Usage

### Automatic Retry with --max-reruns

The `--max-reruns` flag enables automatic retry of failed tests within a single CLI invocation:

```
rainforest run all --max-reruns 2
```

Behavior:
- If tests fail, the CLI automatically triggers a rerun with failed tests
- Continues until all tests pass or max attempts reached
- Returns success (exit 0) only if all tests eventually pass
- Returns failure (exit 1) if failures persist after all retries

Constraints:
- Cannot combine with `--fail-fast` (CLI must wait for completion to determine failures)
- Cannot combine with `--bg` (CLI must monitor results to trigger reruns)

### JUnit Reports with Reruns

When using `--junit-file` with `--max-reruns`, each rerun generates a separate report:
- Initial run: `<filename>`
- First rerun: `<filename>.1`
- Second rerun: `<filename>.2`

### Manual Rerun Workflow

For pipelines that separate initial runs from reruns:

**Initial run job:**
```
rainforest run all --save-run-id run_id.txt
```

**Conditional rerun job:**
```
export RAINFOREST_RUN_ID=$(cat run_id.txt)
rainforest rerun
```

### Handling Run Conflicts

Use `--conflict` to manage concurrent runs:
- `cancel`: Cancel runs in the same environment before starting
- `cancel-all`: Cancel all in-progress runs before starting

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | All tests in the rerun passed |
| 1 | One or more tests failed, or an error occurred |

The CLI returns exit code 1 for:
- Test failures in the rerun
- Invalid or missing run ID
- API errors
- Invalid parameter combinations (e.g., `--fail-fast` with `--max-reruns`)

## API Endpoint

The rerun command calls `POST /runs/{run_id}/rerun_failed` which creates a new run containing only the failed tests from the specified run.
