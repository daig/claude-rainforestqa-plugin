# List comments for a run test

```
GET /1/runs/{run_id}/tests/{test_id}/comments
```

List comments for a run test

## Path Parameters

- `run_id` (integer) **(required)**
  A run ID
- `test_id` (integer) **(required)**
  A test ID

## Responses

### 200
Run test comments retrieved

Returns an array of items.

### 404
Run or test not found

**Response fields:**
- `error` (string)