# Update multiple tests

```
PUT /1/tests
```

Update multiple tests

## Request Body

**Content-Type:** `application/json`

- `category` (enum: 'app', 'site')
  Only update tests with this category
- `exploratory_run_id` (integer)
  Only update created in this exploratory run
- `feature_id` (array)
  Only update tests with this/these feature(s); use `-1` to filter for tests without a feature
- `priority` (enum: 'P1', 'P2', 'P3', '', 'not_prioritized')
  Only update tests with this priority
- `query` (string)
  Only update tests whose title contains, or ID matches, this string
- `result` (enum: 'passed', 'failed', 'no_result')
  Only update tests with a specific result
- `run_group_id` (integer)
  Only update tests in this run group; use `-1` to filter for tests not in any run groups
- `site_id` (array)
  Only update tests for this/these site(s)
- `smart_folder_id` (integer)
  Only update tests in this saved filter
- `state` (array)
  Only update tests that with this state
- `step_query` (string)
  Only update tests whose steps match this string
- `tags` (array)
  Only update tests having all specified tags; use `-1` to filter for untagged tests
- `tests` (string)
  Only update tests matching this criteria. Can be comma-separated list of test ids or 'all' to update all tests
- `type` (enum: 'snippet', 'test')
  Only update tests of this type
- `run_id` (array)
  Only update tests that were in this/these previous run(s)
- `variable` (string)
  Only update tests that contain given variable
- `embedded` (boolean)
  If true, only update tests that are embedded in other tests. If false, only update tests that are not embedded in other tests.
- `owner_id` (integer)
  Only update tests owned by this user; use `-1` to filter for tests without an owner
- `test_language` (enum: 'plain_english', 'rainforest_test_language')
  Only update tests with a specified language
- `new_site_id` (integer)
  The site to update these tests to use
- `browsers` (array)
  List of browsers for this test; you can find a list of possible options via the client API
- `description` (string)
  Test notes
- `reroute_geo` (string)
  Geo to reroute these tests
- `start_uri` (string)
  The path these tests should start at; must start with a /
- `new_state` (enum: 'enabled', 'disabled', 'draft', 'archived')
  The state to update these tests to
- `new_tags` (array)
  The tags to use for these tests (any currently set tags not present will be removed)
- `title` (string)
  Test titles (maximum length: 255 characters)

## Responses

### 200
Tests updated

**Response fields:**
- `ok` (boolean)

### 400
Tests could not be updated

**Response fields:**
- `error` (string)