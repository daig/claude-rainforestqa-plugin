# Create an On-Prem Crowd tester

```
POST /1/on_premise_crowd
```

Create an On-Prem Crowd tester

## Request Body

**Content-Type:** `application/json`

- `email` (string) **(required)**
  Email of the tester
- `name` (string) **(required)**
  Name of the tester

## Responses

### 201
Created On-Prem Crowd tester

**Response fields:**
- `id` (integer)
- `created_at` (string)
- `uuid` (string)
- `name` (string)
- `email` (string)
- `pic` (string)
- `profile_url` (string)

### 400
Could not create On-Prem Crowd tester

**Response fields:**
- `error` (string)