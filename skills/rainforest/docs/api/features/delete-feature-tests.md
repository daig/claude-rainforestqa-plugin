# Remove tests from a feature

```
DELETE /1/features/{id}/tests
```

Remove tests from a feature

## Path Parameters

- `id` (integer) **(required)**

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

## Responses

### 200
Tests removed from feature

**Response fields:**
- `id` (integer)
- `created_at` (string)
- `title` (string)
- `test_count` (integer)
- `updated_at` (string)

### 404
Feature not found

**Response fields:**
- `error` (string)