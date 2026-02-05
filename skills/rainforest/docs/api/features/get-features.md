# List features

```
GET /1/features
```

List features

## Query Parameters

- `title` (string)
  Filter by title (case-insensitive)
- `page` (integer)
  Page of results to display
- `page_size` (integer)
  Number of results to return per page; maximum: 100
- `sort[][title]` (array)
- `sort[][updated_at]` (array)

## Responses

### 200
Features retrieved

Returns an array of items.