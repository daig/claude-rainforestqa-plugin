# Get a run's JUnit XML

```
GET /1/runs/{run_id}/junit
```

Get JUnit.xml for a run containting details of all tests. The format will be JUnit XML, but the content here may change over time.

## Path Parameters

- `run_id` (integer) **(required)**
  A run ID

## Responses

### 200
Run JUnit retrieved

### 400
Run not complete

**Response fields:**
- `error` (string)

### 404
Run not found

**Response fields:**
- `error` (string)