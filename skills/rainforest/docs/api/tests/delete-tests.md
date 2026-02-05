# Delete multiple tests

```
DELETE /1/tests
```

Delete multiple tests

## Query Parameters

- `category` (string)
  Only delete tests with this category
- `exploratory_run_id` (integer)
  Only delete created in this exploratory run
- `priority` (string)
  Only delete tests with this priority
- `query` (string)
  Only delete tests whose title contains, or ID matches, this string
- `result` (string)
  Only delete tests with a specific result
- `run_group_id` (integer)
  Only delete tests in this run group; use `-1` to filter for tests not in any run groups
- `smart_folder_id` (integer)
  Only delete tests in this saved filter
- `step_query` (string)
  Only delete tests whose steps match this string
- `tests` (string)
  Only delete tests matching this criteria. Can be comma-separated list of test ids or 'all' to delete all tests
- `type` (string)
  Only delete tests of this type
- `variable` (string)
  Only delete tests that contain given variable
- `embedded` (boolean)
  If true, only delete tests that are embedded in other tests. If false, only delete tests that are not embedded in other tests.
- `owner_id` (integer)
  Only delete tests owned by this user; use `-1` to filter for tests without an owner
- `test_language` (string)
  Only delete tests with a specified language
- `async` (boolean)
  When true perform the operation asynchronously. Use when you're experiencing timeouts. There is no way to determine if the operation was successful or when it is complete.
- `feature_id[]` (array)
  Only delete tests with this/these feature(s); use `-1` to filter for tests without a feature
- `site_id[]` (array)
  Only delete tests for this/these site(s)
- `state[]` (array)
  Only delete tests that with this state
- `tags[]` (array)
  Only delete tests having all specified tags; use `-1` to filter for untagged tests
- `run_id[]` (array)
  Only delete tests that were in this/these previous run(s)

## Responses

### 200
Tests deleted

**Response fields:**
- `ok` (boolean)

### 400
Tests could not be deleted

**Response fields:**
- `error` (string)