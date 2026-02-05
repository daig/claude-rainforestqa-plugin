# Get a test from a run

```
GET /1/runs/{run_id}/tests/{test_id}
```

Get a test from a run

## Path Parameters

- `run_id` (integer) **(required)**
  A run ID
- `test_id` (integer) **(required)**
  A test ID

## Query Parameters

- `show_rejected_jobs` (boolean)
  Show rejected jobs or not

## Responses

### 200
Run test retrieved

**Response fields:**
- `id` (string)
- `created_at` (string)
- `test_id` (string)
- `title` (string)
- `run_id` (string)
- `result` (string)
- `wisp` (string)
- `step_count` (string)
- `history` (string)
- `state` (string)
- ... and 30 more fields

### 404
Run or test not found

**Response fields:**
- `error` (string)