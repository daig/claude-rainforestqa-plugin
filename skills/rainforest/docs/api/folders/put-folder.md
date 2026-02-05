# Update a folder

```
PUT /1/folders/{id}
```

Update a folder

## Path Parameters

- `id` (integer) **(required)**

## Request Body

**Content-Type:** `application/json`

- `without_tests` (boolean)
  Return folder data without tests and test_count
- `title` (string)
  The title of the folder
- `logic` (array)
  An array of alternating tag expressions and operations. Must have an odd number of elements.
  Array items:
    - `operation` (enum: 'and', 'or')
    - `expression` (object)
      - `tag` (string) **(required)**
        The name of the tag
      - `inclusive` (boolean) **(required)**
        Whether to filter for tests tagged or untagged with the given tag
- `filters` (array)
  An array of filters. Each filter must have one key. Keys may not be reused across filters.
  Array items:
    - `category` (enum: 'app', 'site')
      Only select tests with this category
    - `exploratory_run_id` (integer)
      Only select created in this exploratory run
    - `feature_id` (array)
      Only select tests with this/these feature(s); use `-1` to filter for tests without a feature
    - `priority` (enum: 'P1', 'P2', 'P3', '', 'not_prioritized')
      Only select tests with this priority
    - `query` (string)
      Only select tests whose title contains, or ID matches, this string
    - `result` (enum: 'passed', 'failed', 'no_result')
      Only select tests with a specific result
    - `run_group_id` (integer)
      Only select tests in this run group; use `-1` to filter for tests not in any run groups
    - `site_id` (array)
      Only select tests for this/these site(s)
    - `state` (array)
      Only select tests that with this state
    - `step_query` (string)
      Only select tests whose steps match this string
    - `tests` (string)
      Only select tests matching this criteria. Can be comma-separated list of test ids or 'all' to select all tests
    - `type` (enum: 'snippet', 'test')
      Only select tests of this type
    - `run_id` (array)
      Only select tests that were in this/these previous run(s)
    - `variable` (string)
      Only select tests that contain given variable
    - `embedded` (boolean)
      If true, only select tests that are embedded in other tests. If false, only select tests that are not embedded in other tests.
    - `owner_id` (integer)
      Only select tests owned by this user; use `-1` to filter for tests without an owner
    - `test_language` (enum: 'plain_english', 'rainforest_test_language')
      Only select tests with a specified language
    - `has_comments` (string)

## Responses

### 200
Folder updated

**Response fields:**
- `id` (integer)
- `created_at` (string)
- `title` (string)
- `type` (string)
- `logic` (array)
- `filters` (array)
- `test_count` (integer)
- `tests` (array)
- `updated_at` (string)

### 400
Could not update folder

**Response fields:**
- `error` (string)

### 404
Folder not found

**Response fields:**
- `error` (string)