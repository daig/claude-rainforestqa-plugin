# Update a run

```
PUT /1/runs/{run_id}
```

Update a run

## Path Parameters

- `run_id` (integer) **(required)**
  A run ID

## Request Body

**Content-Type:** `application/json`

- `release` (string)
  Manually entered release information about the release the run is associated with.

## Responses

### 200
Run updated

**Response fields:**
- `id` (integer)
- `created_at` (string)
- `crowd` (string)
- `execution_method` (string)
- `environment` (object)
- `environment_id` (integer)
- `state` (string)
- `mode` (string)
- `description` (string)
- `state_details` (object)
- ... and 30 more fields

### 404
Run not found

**Response fields:**
- `error` (string)

### 409
Run could not be updated due to a timing issue, please try again

**Response fields:**
- `error` (string)