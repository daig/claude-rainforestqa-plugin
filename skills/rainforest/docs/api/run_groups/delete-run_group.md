# Delete a run group

```
DELETE /1/run_groups/{id}
```

Delete a run group

## Path Parameters

- `id` (integer) **(required)**

## Responses

### 200
Run group deleted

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