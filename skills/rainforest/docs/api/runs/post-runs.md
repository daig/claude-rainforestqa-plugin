# Create a new run

```
POST /1/runs
```

Create a new run

## Request Body

**Content-Type:** `application/json`

- `category` (enum: 'app', 'site')
  Only run tests with this category
- `exploratory_run_id` (integer)
  Only run created in this exploratory run
- `feature_id` (array)
  Only run tests with this/these feature(s); use `-1` to filter for tests without a feature
- `priority` (enum: 'P1', 'P2', 'P3', '', 'not_prioritized')
  Only run tests with this priority
- `query` (string)
  Only run tests whose title contains, or ID matches, this string
- `result` (enum: 'passed', 'failed', 'no_result')
  Only run tests with a specific result
- `run_group_id` (integer)
  Only run tests in this run group; use `-1` to filter for tests not in any run groups
- `site_id` (array)
  Only run tests for this/these site(s)
- `smart_folder_id` (integer)
  Only run tests in this saved filter
- `state` (array)
  Only run tests that with this state
- `step_query` (string)
  Only run tests whose steps match this string
- `tags` (array)
  Only run tests having all specified tags; use `-1` to filter for untagged tests
- `tests` (string)
  Only run tests matching this criteria. Can be comma-separated list of test ids or 'all' to run all tests
- `type` (enum: 'snippet', 'test')
  Only run tests of this type
- `run_id` (array)
  Only run tests that were in this/these previous run(s)
- `variable` (string)
  Only run tests that contain given variable
- `embedded` (boolean)
  If true, only run tests that are embedded in other tests. If false, only run tests that are not embedded in other tests.
- `owner_id` (integer)
  Only run tests owned by this user; use `-1` to filter for tests without an owner
- `test_language` (enum: 'plain_english', 'rainforest_test_language')
  Only run tests with a specified language
- `browsers` (array)
  An array of browsers to run this against, overrides the defaults; you can find a list of possible options via the client API
- `execution_method` (enum: 'crowd', 'automation', 'automation_and_crowd', 'on_premise')
  The execution method to use for this run
- `crowd` (enum: 'default', 'on_premise_crowd', 'automation', 'automation_and_crowd')
  The crowd to use for this run
- `description` (string)
  An arbitrary string to associate with the run
- `environment_id` (integer)
  Use a specific environment for this run
- `mode` (enum: 'standard', 'draft')
  Set the run mode to standard or draft
  Default: `standard`
- `release` (string)
  Manually entered release information about the release the run is associated with
- `connection_id` (string)
  Reroute tests through a specific location for this run; values are `default` to turn off, `usa` for USA, `can` for Canada, `deu` for Germany, `sgp` for Singapore, and `aus` for Australia, or the id of a connection if you have a custom connection
- `reroute_geo` (string)
  Deprecated: please use `connection.id` instead
- `webhook` (string)
  HTTP webhook that we will POST notifications to; we expect a confirmation callback for `before_test` webhooks
- `conflict` (enum: 'cancel', 'cancel-all')
  How should we handle current other runs that are in progress; values are `cancel` to cancel runs in the same environment as your new run and `cancel-all` to cancel all runs

## Responses

### 201
Run created

**Response fields:**
- `id` (integer)
- `created_at` (string)
- `crowd` (string)
- `execution_method` (string)
- `environment` (object)
- `environment_id` (integer)
- `state` (string)
- `mode` (string)
- `description` (string)
- `state_details` (object)
- ... and 30 more fields

### 400
Run could not be created

**Response fields:**
- `error` (string)