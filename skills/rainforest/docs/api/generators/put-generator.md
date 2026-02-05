# Update a generator

```
PUT /1/generators/{generator_id}
```

Update a generator

## Path Parameters

- `generator_id` (integer) **(required)**
  A generator ID

## Request Body

**Content-Type:** `application/json`

- `name` (string)
  Name of generator
- `description` (string)
  Description of generator
- `generator_type` (enum: 'custom', 'tabular')
  Generator type
- `data` (array)
  Array of generator row data objects
- `columns` (array)
  Array of column names
  Array items:
    - `name` (string) **(required)**
      Column name
- `reusable` (boolean)
  Whether this generator is to be reusable across tests within a run (only applies for tabular generators)
- `single_use` (boolean)
  Whether this generator's rows will be removed after a single use (only applies for tabular generators)
- `slim` (boolean)
  If true, returns less data in order to reduce latency and response size
  Default: `False`

## Responses

### 200
Generator updated

**Response fields:**
- `id` (integer)
- `created_at` (string)
- `name` (string)
- `description` (string)
- `generator_type` (string)
- `single_use` (boolean)
- `reusable` (boolean)
- `columns` (object)
- `data` (array)
- `row_count` (integer)
- ... and 4 more fields

### 400
Generator could not be updated

**Response fields:**
- `error` (string)

### 404
Generator not found

**Response fields:**
- `error` (string)