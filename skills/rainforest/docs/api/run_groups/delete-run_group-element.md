# Remove an element from a run group

```
DELETE /1/run_groups/{id}/elements/{element_id}
```

Remove an element from a run group

## Path Parameters

- `id` (integer) **(required)**
- `element_id` (integer) **(required)**
  The element ID

## Responses

### 200
Element removed from run group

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