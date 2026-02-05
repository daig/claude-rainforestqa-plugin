# rainforest rm

Removes a test both locally and from the Rainforest platform.

## Syntax

```
rainforest rm /path/to/test/file.rfml
```

## Purpose

Permanently deletes a test by:
1. Removing the test from the Rainforest platform (remote deletion via API)
2. Deleting the local RFML file from your filesystem

The remote deletion happens first. If the API call succeeds, the local file is then removed.

## When to Use

- Permanently deleting obsolete or deprecated tests
- Removing tests that are no longer needed in your test suite
- Cleaning up tests after a feature has been removed

## When NOT to Use

- If you want to temporarily disable a test without deleting it (use `state: disabled` instead)
- If you might need the test again in the future
- If the test is embedded in other tests (see below)

## What Gets Deleted

| Component | Deleted? |
|-----------|----------|
| Local RFML file | Yes |
| Remote test on Rainforest | Yes |
| Test history and results | Depends on Rainforest platform retention |

## Embedded Test References

The CLI does not check for or warn about other tests that embed the deleted test. If you delete a test that is embedded in other tests:

- The embedding tests will have broken references
- Running `rainforest validate` will report errors for missing embedded test IDs
- Running those tests will fail

Before deleting a test, search your RFML files for references to the test's RFML ID:
```
grep -r "your-test-rfml-id" ./spec/rainforest/
```

## Confirmation

There is no confirmation prompt. The command executes immediately and cannot be undone.

## Recovery

Deleted tests cannot be recovered through the CLI. You would need to:
- Re-create the test manually
- Restore from version control if the RFML file was committed
- Contact Rainforest support for potential platform-side recovery options

## Alternative: Disabling Tests

To disable a test without deleting it, set the state field in the RFML file:

```
# state: disabled
```

Valid states are:
- `enabled` - Test runs normally
- `disabled` - Test is skipped in runs but preserved
- `draft` - Test is in draft mode

After changing the state, upload the test:
```
rainforest upload /path/to/test/file.rfml
```
