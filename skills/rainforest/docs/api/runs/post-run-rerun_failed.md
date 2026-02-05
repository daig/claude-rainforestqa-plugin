# Create a rerun

```
POST /1/runs/{run_id}/rerun_failed
```

Rerun failed tests from a previous run

## Path Parameters

- `run_id` (integer) **(required)**
  A run ID

## Request Body

**Content-Type:** `application/json`

- `test_ids` (array)
  Provide a list of ids to rerun only a subset of the failed tests in the run
  Array items:
    - `` (array)
      Provide a list of ids to rerun only a subset of the failed tests in the run
- `conflict` (enum: 'cancel', 'cancel-all')
  How should we handle current other runs that are in progress; values are `cancel` to cancel runs in the same environment as your new run and `cancel-all` to cancel all runs

## Responses

### 201
Rerun created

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
Rerun could not be created

**Response fields:**
- `error` (string)

### 404
Run not found

**Response fields:**
- `error` (string)