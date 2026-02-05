# List usages for a run

```
GET /1/runs/{run_id}/usages
```

List usages for a run

## Path Parameters

- `run_id` (integer) **(required)**
  A run ID

## Responses

### 200
Run usage retrieved

**Response fields:**
- `automated_execution_time` (integer)
- `manual_execution_time` (integer)

### 404
Run not found

**Response fields:**
- `error` (string)