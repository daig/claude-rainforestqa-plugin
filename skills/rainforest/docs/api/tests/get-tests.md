# List tests

```
GET /1/tests
```

List tests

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
- `embedded` (boolean)
  If true, only return tests that are embedded in other tests. If false, only return tests that are not embedded in other tests.
- `owner_id` (integer)
  Only return tests owned by this user; use `-1` to filter for tests without an owner
- `test_language` (string)
  Only return tests with a specified language
- `logic[][operation]` (array)
- `logic[][expression][tag]` (array) **(required)**
  The name of the tag
- `logic[][expression][inclusive]` (array) **(required)**
  Whether to filter for tests tagged or untagged with the given tag
- `sort[][title]` (array)
- `sort[][id]` (array)
- `sort[][updated_at]` (array)
- `sort[][priority]` (array)
- `sort[][created_at]` (array)
- `sort[][owner]` (array)
- `sort[][last_run]` (array)
- `sort[][environment_name]` (array)
- `sort[][last_complete_run_test_completed_at]` (array)
- `sort[][last_complete_run_test_run_id]` (array)
- `sort[][notified_user_name]` (array)
- `sort[][self_healed_at]` (array)
- `sort[][status]` (array)
- `page` (integer)
  Page of results to display
- `page_size` (integer)
  Number of results to return per page; maximum: 100
- `feature_id[]` (array)
  Only return tests with this/these feature(s); use `-1` to filter for tests without a feature
- `site_id[]` (array)
  Only return tests for this/these site(s)
- `state[]` (array)
  Only return tests that with this state
- `tags[]` (array)
  Only return tests having all specified tags; use `-1` to filter for untagged tests
- `run_id[]` (array)
  Only return tests that were in this/these previous run(s)
- `options[]` (array)
  List of extra details to display

## Responses

### 200
Tests retrieved

Returns an array of items.

### 400
Invalid filtering parameters

**Response fields:**
- `error` (string)