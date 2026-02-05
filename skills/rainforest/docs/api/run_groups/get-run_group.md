# Get a run group

```
GET /1/run_groups/{id}
```

Get a run group

## Path Parameters

- `id` (integer) **(required)**

## Responses

### 200
Run group retrieved

**Response fields:**
- `id` (integer)
- `created_at` (string)
- `title` (string)
- `reroute_geo` (string)
- `connection` (object)
- `crowd` (string)
- `execution_method` (string)
- `browsers` (array)
- `schedule` (object)
- `environment` (object)
- ... and 1 more fields

### 404
Run group not found

**Response fields:**
- `error` (string)