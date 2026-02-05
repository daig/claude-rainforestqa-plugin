# Tag a group of tests

```
POST /1/tests/tags
```

Tag a group of tests

## Request Body

**Content-Type:** `application/json`

- `category` (enum: 'app', 'site')
  Only tag tests with this category
- `exploratory_run_id` (integer)
  Only tag created in this exploratory run
- `feature_id` (array)
  Only tag tests with this/these feature(s); use `-1` to filter for tests without a feature
- `priority` (enum: 'P1', 'P2', 'P3', '', 'not_prioritized')
  Only tag tests with this priority
- `query` (string)
  Only tag tests whose title contains, or ID matches, this string
- `result` (enum: 'passed', 'failed', 'no_result')
  Only tag tests with a specific result
- `run_group_id` (integer)
  Only tag tests in this run group; use `-1` to filter for tests not in any run groups
- `site_id` (array)
  Only tag tests for this/these site(s)
- `smart_folder_id` (integer)
  Only tag tests in this saved filter
- `state` (array)
  Only tag tests that with this state
- `step_query` (string)
  Only tag tests whose steps match this string
- `tags` (array)
  Only tag tests having all specified tags; use `-1` to filter for untagged tests
- `tests` (string)
  Only tag tests matching this criteria. Can be comma-separated list of test ids or 'all' to tag all tests
- `type` (enum: 'snippet', 'test')
  Only tag tests of this type
- `run_id` (array)
  Only tag tests that were in this/these previous run(s)
- `variable` (string)
  Only tag tests that contain given variable
- `embedded` (boolean)
  If true, only tag tests that are embedded in other tests. If false, only tag tests that are not embedded in other tests.
- `owner_id` (integer)
  Only tag tests owned by this user; use `-1` to filter for tests without an owner
- `test_language` (enum: 'plain_english', 'rainforest_test_language')
  Only tag tests with a specified language
- `async` (boolean)
  When true perform the operation asynchronously. Use when you're experiencing timeouts. There is no way to determine if the operation was successful or when it is complete.
  Default: `False`
- `tag_with` (string) **(required)**
  List of tags to add

## Responses

### 201
Tag a group of tests

**Response fields:**
- `name` (string)
- `test_count` (integer)
- `snippet_count` (integer)