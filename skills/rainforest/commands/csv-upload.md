# rainforest csv-upload

Creates or updates tabular variables from CSV files for data-driven testing.

## Purpose

Uploads a CSV file to Rainforest and creates a tabular variable from its contents. Tabular variables enable data-driven testing by providing unique data values to each tester or automation agent during test execution.

## What Are Tabular Variables

Tabular variables are dynamic data placeholders that get replaced with actual values during test execution. When a tester runs a test containing tabular variable placeholders (e.g., `{{logins.email}}`), Rainforest assigns them a unique row from the uploaded data, ensuring each tester works with distinct values.

This prevents conflicts when multiple testers execute the same test concurrently, such as login conflicts when testing with shared credentials.

## When to Use

- **Unique credentials**: Provide each tester with distinct login accounts
- **Test data isolation**: Prevent testers from interfering with each other's data
- **Data-driven testing**: Test multiple scenarios using different input values
- **CI/CD pipelines**: Upload fresh test data before each test run

## CSV Format Requirements

The CSV file must follow standard CSV formatting:

- **First row**: Column headers that become variable field names
- **Subsequent rows**: Data values, one row per unique data set
- **Column names**: Converted to lowercase with spaces replaced by underscores

After upload, reference values using the pattern `{{variable_name.column_name}}`. For example, a variable named `logins` with columns `email` and `password` creates placeholders `{{logins.email}}` and `{{logins.password}}`.

## Data Row Requirements

Ensure sufficient rows for your execution method to avoid data exhaustion:

| Execution Method | Minimum Rows Formula |
|------------------|----------------------|
| Automation | (Tests x Platforms x Retries) x 2 |
| Tester Community | (Tests x Platforms) x 6 |

Insufficient rows cause tests to fail when data is exhausted.

## Create vs Update

**Create (default behavior)**: Without `--overwrite-variable`, the command creates a new variable. If a variable with the specified name already exists, the command fails with an error.

**Update (with --overwrite-variable)**: Deletes the existing variable and creates a new one with the uploaded data. This is a complete replacement, not an incremental update.

| Flag | Behavior |
|------|----------|
| (none) | Create new variable; fail if name exists |
| `--overwrite-variable` | Delete existing variable, create new one |

## Single-Use Variables

| Flag | Description |
|------|-------------|
| `--single-use` | Mark variable as single-use |

Single-use variables ensure each data row is used only once across all test runs. Once a row is assigned to a tester, it is marked as consumed and will not be assigned again.

Use single-use variables when:
- Data should only be used once (one-time registration codes, unique identifiers)
- Testing scenarios that invalidate data after use

Without `--single-use`, rows can be reused across different test runs (though never duplicated within a single run).

## Variable Naming

| Flag | Description |
|------|-------------|
| `--name NAME` | Variable name (required) |

The variable name:
- Is required for all uploads
- Must be unique unless using `--overwrite-variable`
- Becomes part of the placeholder syntax: `{{name.column}}`
- Should be descriptive and follow consistent naming conventions

Alias: `--import-variable-name`

## Integration with run

Upload tabular variables as part of a test run using the `run` command flags:

| Flag | Description |
|------|-------------|
| `--import-variable-csv-file PATH` | CSV file to upload |
| `--import-variable-name NAME` | Variable name |
| `--overwrite-variable` | Update existing variable |
| `--single-use` | Mark as single-use |

This uploads the variable immediately before the run starts, ensuring tests use fresh data. Particularly useful in CI/CD pipelines where test data changes between runs.

## Syntax

```
rainforest csv-upload --name <NAME> [options] <PATH>
```

## Options Reference

| Option | Description |
|--------|-------------|
| `--name, --import-variable-name NAME` | Variable name (required) |
| `--overwrite-variable, --overwrite` | Replace existing variable |
| `--single-use` | Mark as single-use |
| `--csv-file PATH` | DEPRECATED: Use positional argument |
