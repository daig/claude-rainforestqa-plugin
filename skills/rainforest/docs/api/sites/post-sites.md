# Create a new site

```
POST /1/sites
```

Create a new site - creates corresponding site-environments for each environment as well

## Request Body

**Content-Type:** `application/json`

- `name` (string) **(required)**
  The name of the new site
- `default_url` (string)
  Default URL for site-environments
- `default` (boolean)
  Set this site as the default
- `category` (enum: 'site', 'ios', 'android')
  Set the type of url
  Default: `site`
- `ai_generation_rules` (string)
  Set the AI generation rules for the site

## Responses

### 201
Site created

**Response fields:**
- `id` (integer)
- `created_at` (string)
- `name` (string)
- `default` (boolean)
- `category` (string)
- `ai_generation_rules` (string)
- `snippet_count` (integer)
- `test_count` (integer)

### 400
Site could not be created

**Response fields:**
- `error` (string)