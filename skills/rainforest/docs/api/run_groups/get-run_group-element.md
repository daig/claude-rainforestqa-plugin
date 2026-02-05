# Get an element from a run group

```
GET /1/run_groups/{id}/elements/{element_id}
```

Get an element from a run group

## Path Parameters

- `id` (integer) **(required)**
- `element_id` (integer) **(required)**
  The element ID

## Responses

### 200
Run group element retrieved

**Response fields:**
- `id` (integer)
- `created_at` (string)
- `run_group_id` (integer)
- `run_group_title` (string)
- `type` (string)
- `element` (object)

### 404
Run group or element not found

**Response fields:**
- `error` (string)