# List sites and environments

```
GET /1/site_environments
```

List sites and environments

## Query Parameters

- `include_site_test_count` (boolean)
  Includes test count for each site if set to true
- `slim` (boolean)
  If true, returns less data in order to reduce latency and response size

## Responses

### 200
Sites and environments retrieved

Returns an array of items.