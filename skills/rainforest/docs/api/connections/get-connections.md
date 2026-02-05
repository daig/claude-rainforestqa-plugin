# List connections

```
GET /1/connections
```

List connections

## Query Parameters

- `page` (integer)
  Page of results to display
- `page_size` (integer)
  Number of results to return per page; maximum: 100

## Responses

### 200
List connections

**Response fields:**
- `id` (string)
- `created_at` (string)
- `name` (string)
- `api_token` (string)
- `state` (string)
- `link_state` (string)
- `type` (string)