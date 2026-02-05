# rainforest report

## Purpose

Generates a JUnit XML report from a completed Rainforest run. This command fetches test results from the Rainforest API and outputs them in JUnit format, which is the standard format consumed by CI/CD systems for test result visualization and tracking.

## When to Use

- **Background run reporting**: Fetch results for runs started with `--bg` (background mode) that have since completed
- **Historical reporting**: Generate reports for past runs that were not created with `--junit-file` at runtime
- **CI/CD integration**: Produce JUnit reports for pipelines that need test results in XML format
- **Separate monitoring workflows**: When run creation and result collection are handled by different pipeline stages
- **Re-generating reports**: Create additional copies of reports or generate reports that were missed

## When NOT to Use

- **Runs in foreground mode**: Use `rainforest run --junit-file results.xml` instead - it generates the report automatically when the run completes
- **Runs still in progress**: The report command requires a completed run; it will return incomplete or empty data for active runs
- **Real-time monitoring**: Use `rainforest run --wait <run_id>` to monitor an in-progress run and generate reports upon completion

## vs --junit-file on run

| Approach | When Report is Generated | Use Case |
|----------|-------------------------|----------|
| `rainforest run --junit-file` | Automatically when run completes | Foreground runs where CLI waits for completion |
| `rainforest report <run_id>` | On-demand after run completes | Background runs, historical runs, or separate pipeline stages |

Key differences:
- `--junit-file` on `run` requires foreground mode (incompatible with `--bg`)
- `report` command can be called any time after a run completes
- `report` allows fetching results from runs started by other processes or the web UI
- `--junit-file` on `run` blocks until completion; `report` is a point-in-time fetch

## Run Must Be Complete

The `report` command fetches results via the Rainforest API endpoint `GET /runs/{run_id}/junit.xml`. The API returns whatever results are available at the time of the request:

- **Completed run**: Full report with all test results
- **In-progress run**: Partial results (only completed tests included)
- **Queued/validating run**: Minimal or empty report

For accurate reporting, ensure the run has reached a final state (`passed`, `failed`, or `aborted`) before calling `report`. You can check run status via the Rainforest web UI or by using `rainforest run --wait <run_id>` to block until completion.

## Output Options

| Option | Behavior |
|--------|----------|
| `--junit-file <path>` | Write JUnit XML to the specified file |
| (no option) | Output JUnit XML to stdout |

When writing to a file, the CLI creates or overwrites the file at the specified path. Parent directories must exist.

**Note**: Despite the option being named `--junit-file`, the CLI currently requires this flag to be specified - it will error with "JUnit output file not specified" if omitted. To output to stdout, the workaround is to use `/dev/stdout` as the path.

## JUnit Format

The generated JUnit XML follows the standard schema and includes:

| Element | Content |
|---------|---------|
| `<testsuite>` | Container with run-level metadata (name, tests count, failures, time) |
| `<testcase>` | One per test in the run |
| `name` attribute | Test title |
| `time` attribute | Test execution duration in seconds |
| `<failure>` element | Present for failed tests, contains failure details |

The format is compatible with:
- Jenkins JUnit plugin
- CircleCI test summary
- GitHub Actions test reporting
- Bamboo test results
- Most CI/CD systems that accept JUnit XML

## CI/CD Usage

### Fetching Reports for Background Runs

When using `--bg` to start runs asynchronously, the CLI exits before results are available. To collect results later:

**Option 1: Save run ID, fetch later**
```
# Start run, save ID
rainforest run all --bg --save-run-id run_id.txt

# ... later, after run completes ...
rainforest report $(cat run_id.txt) --junit-file results.xml
```

**Option 2: Use separate monitoring step**
The monitoring step can use `--wait` to block until completion, then the report step fetches results:
```
# Step 1: Start run
rainforest run all --bg --save-run-id run_id.txt

# Step 2: Wait for completion (separate job/step)
rainforest run --wait $(cat run_id.txt)

# Step 3: Generate report
rainforest report $(cat run_id.txt) --junit-file results.xml
```

### Pipeline Patterns

**Decoupled run/report stages**: Useful when the run stage has different timeout requirements than the reporting stage, or when reports need to be generated conditionally.

**Multiple report consumers**: Run `report` multiple times to write to different files or locations if multiple systems need the results.

**Retry-safe reporting**: Since `report` is idempotent, you can safely retry it if the initial fetch fails due to transient errors.

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Report generated successfully |
| 1 | Error (missing run ID, invalid run ID, API error, file write error) |

The exit code reflects whether the report was successfully generated, not whether the tests passed. A report for a failed run still exits with code 0.

## API Endpoint

The command calls `GET /runs/{run_id}/junit.xml` which returns the JUnit XML content directly.
