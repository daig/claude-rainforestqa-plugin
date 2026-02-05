# Get historical credit usage for runs

```
GET /1/runs/historical_usage
```

List historical credit usage for runs

## Query Parameters

- `page` (integer)
  Page of results to display
- `page_size` (integer)
  Number of results to return per page; maximum: 100

## Responses

### 200
Runs usage retrieved

Returns an array of items.