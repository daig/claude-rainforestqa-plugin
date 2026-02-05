# Create a new run group run

```
POST /1/run_groups/{id}/runs
```

Create a new run group run

## Path Parameters

- `id` (integer) **(required)**

## Request Body

**Content-Type:** `application/json`

- `browsers` (array)
  An array of browsers to run this against, overrides the defaults; you can find a list of possible options via the client API
  Array items:
    - `` (array)
      An array of browsers to run this against, overrides the defaults; you can find a list of possible options via the client API
- `execution_method` (enum: 'crowd', 'automation', 'automation_and_crowd', 'on_premise')
  The execution method to use for this run
- `crowd` (enum: 'default', 'on_premise_crowd', 'automation', 'automation_and_crowd')
  The crowd to use for this run
- `description` (string)
  An arbitrary string to associate with the run
- `environment_id` (integer)
  Use a specific environment for this run
- `release` (string)
  Manually entered release information about the release the run is associated with
- `connection_id` (string)
  Reroute tests through a specific location for this run; values are `default` to turn off, `usa` for USA, `can` for Canada, `deu` for Germany, `sgp` for Singapore, and `aus` for Australia, or the id of a connection if you have a custom connection
- `reroute_geo` (string)
  Deprecated: please use `connection_id` instead
- `conflict` (enum: 'cancel', 'cancel-all')
  How should we handle current other runs that are in progress; values are `cancel` to cancel runs in the same environment as your new run and `cancel-all` to cancel all runs

## Responses

### 201
Run created

**Response fields:**
- `id` (integer)
- `created_at` (string)
- `crowd` (string)
- `execution_method` (string)
- `environment` (object)
- `environment_id` (integer)
- `state` (string)
- `mode` (string)
- `description` (string)
- `state_details` (object)
- ... and 30 more fields

### 400
Run group could not created

**Response fields:**
- `error` (string)