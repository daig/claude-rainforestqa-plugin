# List runs

```
GET /1/runs
```

List runs

## Query Parameters

- `created_at[gte]` (string)
  Only runs created at or after this time; must be used with `created_at[lt]`
- `created_at[lt]` (string)
  Only runs created before this time; must be used with `created_at[gte]`
- `execution_method` (string)
  Only runs executed using this method
- `crowd` (string)
  Only runs against this crowd
- `environment_id` (integer)
  Only runs against this/these environment(s)
- `mode` (string)
  Only runs with this mode
- `query` (string)
  Only runs that have an id that matches this query or runs that have a description which contains the query
- `release` (string)
  Only runs matching this release
- `result` (string)
  Only runs with this result
- `run_group_id` (integer)
  Only runs for this/these run group(s)
- `source` (string)
  Only runs from this source
- `state` (string)
  Only runs in this state
- `user_id` (integer)
  Only runs created by this/these user(s)
- `branch_id` (integer)
  Only runs created on this/these branch(es)
- `sort[][id]` (array)
- `sort[][description]` (array)
- `sort[][created_at]` (array)
- `page` (integer)
  Page of results to display
- `page_size` (integer)
  Number of results to return per page; maximum: 100

## Responses

### 200
Runs retrieved

Returns an array of items.

### 400
Could not list runs using provided parameters

**Response fields:**
- `error` (string)