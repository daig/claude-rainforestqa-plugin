# Add an element to a run group

```
POST /1/run_groups/{id}/elements
```

Add an element to a run group

## Path Parameters

- `id` (integer) **(required)**

## Request Body

**Content-Type:** `application/json`

- `type` (enum: 'feature', 'filter', 'tag', 'test') **(required)**
  The element's type
- `element_id` (integer)
  The feature, filter, or test's id
- `name` (string)
  The tag's name

## Responses

### 201
Element added to run group

**Response fields:**
- `id` (integer)
- `created_at` (string)
- `run_group_id` (integer)
- `run_group_title` (string)
- `type` (string)
- `element` (object)

### 400
Element could not be added to run group

**Response fields:**
- `error` (string)

### 404
Run group or element not found

**Response fields:**
- `error` (string)