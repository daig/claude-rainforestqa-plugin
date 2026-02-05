# Duplicate multiple tests

```
POST /1/tests/duplicate
```

Duplicate multiple tests

## Request Body

**Content-Type:** `application/json`

- `category` (enum: 'app', 'site')
  Only copy tests with this category
- `exploratory_run_id` (integer)
  Only copy created in this exploratory run
- `feature_id` (array)
  Only copy tests with this/these feature(s); use `-1` to filter for tests without a feature
- `priority` (enum: 'P1', 'P2', 'P3', '', 'not_prioritized')
  Only copy tests with this priority
- `query` (string)
  Only copy tests whose title contains, or ID matches, this string
- `result` (enum: 'passed', 'failed', 'no_result')
  Only copy tests with a specific result
- `run_group_id` (integer)
  Only copy tests in this run group; use `-1` to filter for tests not in any run groups
- `site_id` (array)
  Only copy tests for this/these site(s)
- `smart_folder_id` (integer)
  Only copy tests in this saved filter
- `state` (array)
  Only copy tests that with this state
- `step_query` (string)
  Only copy tests whose steps match this string
- `tags` (array)
  Only copy tests having all specified tags; use `-1` to filter for untagged tests
- `tests` (string)
  Only copy tests matching this criteria. Can be comma-separated list of test ids or 'all' to copy all tests
- `type` (enum: 'snippet', 'test')
  Only copy tests of this type
- `run_id` (array)
  Only copy tests that were in this/these previous run(s)
- `variable` (string)
  Only copy tests that contain given variable
- `embedded` (boolean)
  If true, only copy tests that are embedded in other tests. If false, only copy tests that are not embedded in other tests.
- `owner_id` (integer)
  Only copy tests owned by this user; use `-1` to filter for tests without an owner
- `test_language` (enum: 'plain_english', 'rainforest_test_language')
  Only copy tests with a specified language
- `async` (boolean)
  When true perform the operation asynchronously. Use when you're experiencing timeouts. There is no way to determine if the operation was successful or when it is complete.
  Default: `False`

## Responses

### 200
Tests duplicated

**Response fields:**
- `ok` (boolean)

### 202
Tests scheduled to be duplicated

**Response fields:**
- `ok` (boolean)

### 400
Tests could not be duplicated

**Response fields:**
- `error` (string)