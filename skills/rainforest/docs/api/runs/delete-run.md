# Cancel a run

```
DELETE /1/runs/{run_id}
```

Cancel a run

## Path Parameters

- `run_id` (integer) **(required)**
  A run ID

## Responses

### 200
Run canceled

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

### 404
Run not found

**Response fields:**
- `error` (string)

### 409
Run could not be canceled

**Response fields:**
- `error` (string)