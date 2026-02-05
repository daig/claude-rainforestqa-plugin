# Get list of run group elements directly or indirectly linked to the test

```
GET /1/tests/{test_id}/run_group_elements
```

Get list of run group elements directly or indirectly linked to the test

## Path Parameters

- `test_id` (integer) **(required)**
  A test ID

## Responses

### 200
Get list of run group elements directly or indirectly linked to the test

**Response fields:**
- `id` (integer)
- `created_at` (string)
- `run_group_id` (integer)
- `run_group_title` (string)
- `type` (string)
- `element` (object)