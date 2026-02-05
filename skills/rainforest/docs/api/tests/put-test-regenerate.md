# Regenerate a test with AI from a new prompt

```
PUT /1/tests/{test_id}/regenerate
```

Regenerate a test with AI from a new prompt

## Path Parameters

- `test_id` (integer) **(required)**
  A test ID

## Request Body

**Content-Type:** `application/json`

- `ai_mode` (enum: 'self-heal')
  Set to `self-heal` to turn on self-healing for snippets
- `browsers` (array)
  List of browsers that the test runs on by default; you can find a list of possible options via the client API
- `category` (enum: 'site', 'app')
  Test category
- `description` (string)
  Test notes
- `environment_id` (integer)
  Environment used to get initial_navigate_url (only concerns Visual Editor tests)
- `feature_id` (integer)
  Test feature
- `owner_id` (integer)
  Test owner
- `priority` (enum: 'P1', 'P2', 'P3', '')
  Test priority
- `prompt` (string)
  Prompt for self-healing snippets or AI generated tests
- `prompt_credentials` (string)
  Prompt Credentials for AI generated tests
- `reroute_geo` (string)
  Geo to reroute this test
- `rfml_id` (string)
  RFML ID for this test
- `site_id` (integer)
  Tested site
- `start_uri` (string)
  The path this test starts at; if present, must start with a /
- `state` (enum: 'enabled', 'disabled', 'draft', 'archived')
  Test state
- `tags` (array)
  Test tags
- `title` (string)
  Test title (maximum length: 255 characters)
- `type` (enum: 'snippet', 'test')
  The type of test to create
- `atc_settings` (object)
  - `delay_after` (integer) **(required)**
    Delay(seconds) in execution after every verb
- `slim` (boolean)
  If true, returns less data in order to reduce latency and response size
  Default: `False`

## Responses

### 200
Test regeneration started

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

### 400
Test could not be regenerated

**Response fields:**
- `error` (string)