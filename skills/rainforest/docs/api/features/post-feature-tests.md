# Add tests to a feature

```
POST /1/features/{id}/tests
```

Add tests to a feature

## Path Parameters

- `id` (integer) **(required)**

## Request Body

**Content-Type:** `application/json`

- `category` (enum: 'app', 'site')
  Only return tests with this category
- `exploratory_run_id` (integer)
  Only return created in this exploratory run
- `feature_id` (array)
  Only return tests with this/these feature(s); use `-1` to filter for tests without a feature
- `priority` (enum: 'P1', 'P2', 'P3', '', 'not_prioritized')
  Only return tests with this priority
- `query` (string)
  Only return tests whose title contains, or ID matches, this string
- `result` (enum: 'passed', 'failed', 'no_result')
  Only return tests with a specific result
- `run_group_id` (integer)
  Only return tests in this run group; use `-1` to filter for tests not in any run groups
- `site_id` (array)
  Only return tests for this/these site(s)
- `smart_folder_id` (integer)
  Only return tests in this saved filter
- `state` (array)
  Only return tests that with this state
- `step_query` (string)
  Only return tests whose steps match this string
- `tags` (array)
  Only return tests having all specified tags; use `-1` to filter for untagged tests
- `tests` (string)
  Only return tests matching this criteria. Can be comma-separated list of test ids or 'all' to return all tests
- `run_id` (array)
  Only return tests that were in this/these previous run(s)
- `variable` (string)
  Only return tests that contain given variable
- `embedded` (boolean)
  If true, only return tests that are embedded in other tests. If false, only return tests that are not embedded in other tests.
- `owner_id` (integer)
  Only return tests owned by this user; use `-1` to filter for tests without an owner
- `test_language` (enum: 'plain_english', 'rainforest_test_language')
  Only return tests with a specified language

## Responses

### 201
Tests added to feature

**Response fields:**
- `id` (integer)
- `created_at` (string)
- `title` (string)
- `test_count` (integer)
- `updated_at` (string)

### 400
Can't add snippets to a Feature

**Response fields:**
- `error` (string)

### 404
Feature not found

**Response fields:**
- `error` (string)