# List generators

```
GET /1/generators
```

List generators

## Query Parameters

- `generator_type` (string)
  Only return generators of this type
- `name` (string)
  Filter by name (case-insensitive)
- `page` (integer)
  Page of results to display
- `page_size` (integer)
  Number of results to return per page; maximum: 100
- `slim` (boolean)
  If true, returns less data in order to reduce latency and response size

## Responses

### 200
Generators retrieved

Returns an array of items.