# Remove tags from a group of tests

```
DELETE /1/tests/tags
```

Untag a group of tests

## Query Parameters

- `category` (string)
  Only untag tests with this category
- `exploratory_run_id` (integer)
  Only untag created in this exploratory run
- `priority` (string)
  Only untag tests with this priority
- `query` (string)
  Only untag tests whose title contains, or ID matches, this string
- `result` (string)
  Only untag tests with a specific result
- `run_group_id` (integer)
  Only untag tests in this run group; use `-1` to filter for tests not in any run groups
- `smart_folder_id` (integer)
  Only untag tests in this saved filter
- `step_query` (string)
  Only untag tests whose steps match this string
- `tests` (string)
  Only untag tests matching this criteria. Can be comma-separated list of test ids or 'all' to untag all tests
- `type` (string)
  Only untag tests of this type
- `variable` (string)
  Only untag tests that contain given variable
- `embedded` (boolean)
  If true, only untag tests that are embedded in other tests. If false, only untag tests that are not embedded in other tests.
- `owner_id` (integer)
  Only untag tests owned by this user; use `-1` to filter for tests without an owner
- `test_language` (string)
  Only untag tests with a specified language
- `async` (boolean)
  When true perform the operation asynchronously. Use when you're experiencing timeouts. There is no way to determine if the operation was successful or when it is complete.
- `untag_with` (string) **(required)**
  List of tags to remove
- `feature_id[]` (array)
  Only untag tests with this/these feature(s); use `-1` to filter for tests without a feature
- `site_id[]` (array)
  Only untag tests for this/these site(s)
- `state[]` (array)
  Only untag tests that with this state
- `tags[]` (array)
  Only untag tests having all specified tags; use `-1` to filter for untagged tests
- `run_id[]` (array)
  Only untag tests that were in this/these previous run(s)

## Responses

### 204
Untag a group of tests