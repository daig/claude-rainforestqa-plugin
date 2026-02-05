# Get a run

```
GET /1/runs/{run_id}
```

Get a run

## Path Parameters

- `run_id` (integer) **(required)**
  A run ID

## Query Parameters

- `slim` (boolean)
  If true, returns less data in order to reduce latency and response size

## Responses

### 200
Run retrieved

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