# Mark tests as viewed

```
POST /1/runs/{run_id}/tests/mark_as_viewed
```

Mark test results as viewed

## Path Parameters

- `run_id` (integer) **(required)**
  A run ID

## Request Body

**Content-Type:** `application/json`

- `tests` (array) **(required)**
  An array of test ids to mark as viewed

## Responses

### 201
Tests marked as viewed

Returns an array of items.

### 404
Run not found

**Response fields:**
- `error` (string)