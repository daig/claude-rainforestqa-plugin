# Get a step from a run

```
GET /1/runs/{run_id}/steps/{step_id}
```

Get a step from a run

## Path Parameters

- `run_id` (integer) **(required)**
  A run ID
- `step_id` (integer) **(required)**
  A step ID

## Query Parameters

- `include_feedback` (boolean)
  Include tester feedback?
- `show_rejected_jobs` (boolean)
  Show rejected jobs?
- `browsers[]` (array)
  Only include certain browsers in the result

## Responses

### 200
Retrieved run step

**Response fields:**
- `id` (integer)
- `created_at` (string)
- `test_id` (string)
- `action` (string)
- `response` (string)
- `rfa_action` (string)
- `start_uri` (string)
- `redirection` (string)
- `is_conditional_step` (string)
- `is_generate_steps_action` (string)
- ... and 1 more fields

### 404
Run or step not found

**Response fields:**
- `error` (string)