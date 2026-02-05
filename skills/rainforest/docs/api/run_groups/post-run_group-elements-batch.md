# Add multiple elements to a run group

```
POST /1/run_groups/{id}/elements/batch
```

Add multiple elements to a run group

## Path Parameters

- `id` (integer) **(required)**

## Request Body

**Content-Type:** `application/json`

- `elements` (array) **(required)**
  Elements to be added to the run group
  Array items:
    - `type` (enum: 'feature', 'filter', 'tag', 'test') **(required)**
      The element's type
    - `element_id` (integer)
      The feature, filter, or test's id
    - `name` (string)
      The tag's name

## Responses

### 201
Element(s) added to run group

### 400
Element(s) could not be added to run group

**Response fields:**
- `error` (string)

### 404
Run group or element not found

**Response fields:**
- `error` (string)