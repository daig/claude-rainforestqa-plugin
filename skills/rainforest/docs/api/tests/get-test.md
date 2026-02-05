# Get a test

```
GET /1/tests/{test_id}
```

Get a test

## Path Parameters

- `test_id` (integer) **(required)**
  A test ID

## Query Parameters

- `slim` (boolean)
  If true, returns less data in order to reduce latency and response size
- `environment_id` (integer)
  Environment ID used to get initial_navigate_url
- `test_version_id` (integer)
  Test version ID used to get specific version details
- `test_event_id` (integer)
  Test event ID used to get timestamp from
- `options[]` (array)
  Extra details to display: steps, wisp

## Responses

### 200
Get a test

**Response fields:**
- `id` (string)
- `created_at` (string)
- `test_id` (string)
- `title` (string)
- `result` (string)
- `wisp` (string)
- `prompt` (string)
- `prompt_credentials` (string)
- `ai_mode` (string)
- `state` (string)
- ... and 41 more fields