# List tests for a run

```
GET /1/runs/{run_id}/tests
```

List tests for a run

## Path Parameters

- `run_id` (integer) **(required)**
  A run ID

## Query Parameters

- `category` (string)
  Only return tests with this category
- `exploratory_run_id` (integer)
  Only return created in this exploratory run
- `priority` (string)
  Only return tests with this priority
- `query` (string)
  Only return tests whose title contains, or ID matches, this string
- `result` (string)
  Only return tests with a specific result
- `run_group_id` (integer)
  Only return tests in this run group; use `-1` to filter for tests not in any run groups
- `smart_folder_id` (integer)
  Only return tests in this saved filter
- `step_query` (string)
  Only return tests whose steps match this string
- `tests` (string)
  Only return tests matching this criteria. Can be comma-separated list of test ids or 'all' to return all tests
- `type` (string)
  Only return tests of this type
- `variable` (string)
  Only return tests that contain given variable
- `environment_id` (integer)
  Only return that were run in the specified environment
- `has_comments` (boolean)
  Only return tests with or without comments
- `latest_only` (boolean)
  Only the latest results for a test
- `release` (string)
  Only return tests that were run in the specified release
- `sort[][title]` (array)
- `sort[][priority]` (array)
- `sort[][duration]` (array)
- `sort[][result]` (array)
- `sort[][failure_status]` (array)
- `sort[][failed_snippet]` (array)
- `page` (integer)
  Page of results to display
- `page_size` (integer)
  Number of results to return per page; maximum: 100
- `slim` (boolean)
  If true, returns less data in order to reduce latency and response size
- `feature_id[]` (array)
  Only return tests with this/these feature(s); use `-1` to filter for tests without a feature
- `site_id[]` (array)
  Only return tests for this/these site(s)
- `state[]` (array)
  Only return tests that with this state
- `tags[]` (array)
  Only return tests having all specified tags; use `-1` to filter for untagged tests

## Responses

### 200
Run tests retrieved

Returns an array of items.

### 404
Run not found

**Response fields:**
- `error` (string)