# Create a new generator

```
POST /1/generators
```

Create a new generator

## Request Body

**Content-Type:** `application/json`

- `name` (string) **(required)**
  Name of generator
- `description` (string) **(required)**
  Description of generator
- `generator_type` (enum: 'custom', 'tabular')
  Generator type
  Default: `tabular`
- `data` (array)
  Array of generator row data objects
- `columns` (array)
  Array of column names
  Array items:
    - `name` (string) **(required)**
      Column name
- `reusable` (boolean)
  Whether this generator is to be reusable across tests within a run (only applies for tabular generators)
  Default: `False`
- `single_use` (boolean)
  Whether this generator's rows will be removed after a single use (only applies for tabular generators)
  Default: `False`
- `slim` (boolean)
  If true, returns less data in order to reduce latency and response size
  Default: `False`

## Responses

### 201
Generator created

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
Generator could not be created

**Response fields:**
- `error` (string)