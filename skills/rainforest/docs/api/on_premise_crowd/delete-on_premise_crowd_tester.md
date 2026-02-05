# Delete an On-Prem Crowd tester

```
DELETE /1/on_premise_crowd/{worker_id}
```

Delete an On-Prem Crowd tester

## Path Parameters

- `worker_id` (integer) **(required)**
  A worker ID

## Responses

### 200
Deleted On-Prem Crowd tester

**Response fields:**
- `id` (integer)
- `created_at` (string)
- `uuid` (string)
- `name` (string)
- `email` (string)
- `pic` (string)
- `profile_url` (string)

### 404
On-Prem Crowd tester not found

**Response fields:**
- `error` (string)