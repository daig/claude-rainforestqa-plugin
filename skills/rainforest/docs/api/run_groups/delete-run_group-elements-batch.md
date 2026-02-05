# Remove multiple elements from a run group

```
DELETE /1/run_groups/{id}/elements/batch
```

Remove multiple elements from a run group

## Path Parameters

- `id` (integer) **(required)**

## Query Parameters

- `elements[][type]` (array) **(required)**
  The element's type
- `elements[][element_id]` (array)
  The feature, filter, or test's id
- `elements[][name]` (array)
  The tag's name

## Responses

### 200
Element(s) removed from run group

**Response fields:**
- `ok` (boolean)

### 404
Run group or element not found

**Response fields:**
- `error` (string)