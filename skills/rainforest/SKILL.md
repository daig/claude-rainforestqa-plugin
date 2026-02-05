---
name: rainforest
description: >
  RainforestQA testing service, CLI and API reference. Use when working with rainforest CLI
  commands, API endpoints, test runs, RFML tests, run groups, CI/CD integration, or Direct Connect.
  Triggers: rainforest, rainforest-qa, rfml, test run, run group, qa automation, rainforest API.
argument-hint: "<command-or-topic>"
allowed-tools:
  - Bash
  - Glob
  - Grep
  - Read
---

# RainforestQA Reference

Query: **$ARGUMENTS**

## Quick Navigation

| If looking for... | Read... |
|-------------------|---------|
| CLI command syntax/options | [cli-reference.md](cli-reference.md) |
| How to write RFML tests | [docs/rfml-guide.md](docs/rfml-guide.md) |
| RFML field/syntax reference | [docs/rfml-reference.md](docs/rfml-reference.md) |
| API endpoint details | [docs/openapi.yaml](docs/openapi.yaml) (see below) |
| AI test generation prompts | [docs/ai-test-generation-prompts.md](docs/ai-test-generation-prompts.md) |
| Test creation features | [docs/test-creation/](docs/test-creation/) |
| CI/CD integration | [docs/developer-tools/](docs/developer-tools/) |

## CLI vs API Decision Guide

**Use CLI when:**
- Running tests in CI/CD pipelines (token-efficient, JUnit output)
- Managing RFML files locally (validation, upload, download)
- Need automatic retries (`--max-reruns`)
- Using Direct Connect for internal environments
- Working with branches

**Use API when:**
- Managing users, permissions, or connections
- Bulk operations on tests (update/delete with filters)
- Need advanced filtering (15+ parameters vs CLI's 5)
- Integrating webhooks
- Duplicating tests or managing attachments
- Calculating credit costs before runs

**Token efficiency:** CLI uses 30-70% fewer tokens for equivalent tasks.

**Authentication:**
- CLI: `RAINFOREST_API_TOKEN` environment variable
- API: `CLIENT_TOKEN` header

## API Response Handling

API responses return arrays on success but objects on error. Always check for errors before parsing:

```bash
# WRONG - fails if response is an error object
curl -s ... | jq '.[] | {id, title}'

# CORRECT - check response type first
curl -s ... | jq 'if type == "array" then .[] | {id, title} else . end'

# CORRECT - check for error field
curl -s ... | jq 'if .error then "Error: \(.error)" else .[] | {id, title} end'

# Practical pattern - store response and check
response=$(curl -s -H "CLIENT_TOKEN: $RAINFOREST_API_TOKEN" "https://app.rainforestqa.com/api/1/runs")
if echo "$response" | jq -e '.error' > /dev/null 2>&1; then
  echo "Error: $(echo "$response" | jq -r '.error')"
else
  echo "$response" | jq '.[] | {id, description, result}'
fi
```

## OpenAPI Navigation Guide

The [openapi.yaml](docs/openapi.yaml) file (11K lines) contains the complete API specification. Use `yq` for targeted extraction.

**File structure:**
- `.tags` - API resource categories
- `.paths` - All endpoints by path
- `.components.schemas` - Request/response schemas (89 schemas)

**yq extraction patterns:**

```bash
# Get endpoint by path and method
yq '.paths["/1/runs"].post' docs/openapi.yaml
yq '.paths["/1/tests/{test_id}"].get' docs/openapi.yaml

# Get schema
yq '.components.schemas.Run' docs/openapi.yaml
yq '.components.schemas["post-runs"]' docs/openapi.yaml   # request body schema

# Discovery - list all paths or schemas
yq '.paths | keys' docs/openapi.yaml
yq '.components.schemas | keys' docs/openapi.yaml

# Find path by operationId
yq '.paths | to_entries | .[] | select(.value[].operationId == "post-runs") | .key' docs/openapi.yaml

# List operations by HTTP method
yq '.paths | to_entries[] | select(.value.get.operationId) | .key + " " + .value.get.operationId' docs/openapi.yaml
yq '.paths | to_entries[] | select(.value.post.operationId) | .key + " " + .value.post.operationId' docs/openapi.yaml

# Get endpoint parameters
yq '.paths["/1/runs"].get.parameters' docs/openapi.yaml

# Filter paths by pattern
yq '.paths | keys | .[] | select(. == "*test*")' docs/openapi.yaml
```

**operationId pattern:** `{verb}-{resource}` (e.g., `post-runs`, `get-test`, `put-test-regenerate`)

## Core Reference Files

| File | Purpose |
|------|---------|
| [cli-reference.md](cli-reference.md) | All CLI commands, options, examples |
| [docs/rfml-reference.md](docs/rfml-reference.md) | RFML syntax: fields, metadata, step format |
| [docs/rfml-guide.md](docs/rfml-guide.md) | RFML patterns: project setup, snippets, data, workflows |
| [docs/openapi.yaml](docs/openapi.yaml) | Complete REST API specification |
| [docs/ai-test-generation-prompts.md](docs/ai-test-generation-prompts.md) | Writing prompts for AI test generation |

## CLI Commands

| Command | Documentation |
|---------|---------------|
| `run` | [commands/run.md](commands/run.md) |
| `rerun` | [commands/rerun.md](commands/rerun.md) |
| `new` | [commands/new.md](commands/new.md) |
| `validate` | [commands/validate.md](commands/validate.md) |
| `upload` | [commands/upload.md](commands/upload.md) |
| `download` | [commands/download.md](commands/download.md) |
| `rm` | [commands/rm.md](commands/rm.md) |
| `csv-upload` | [commands/csv-upload.md](commands/csv-upload.md) |
| `mobile-upload` | [commands/mobile-upload.md](commands/mobile-upload.md) |
| `report` | [commands/report.md](commands/report.md) |
| `branch` | [commands/branch.md](commands/branch.md) |
| `direct-connect` | [commands/direct-connect.md](commands/direct-connect.md) |
| List commands | [commands/list-commands.md](commands/list-commands.md) |

## API Resources

| Resource | Endpoint docs |
|----------|---------------|
| Runs | [docs/api/runs/](docs/api/runs/) |
| Tests | [docs/api/tests/](docs/api/tests/) |
| Run Groups | [docs/api/run_groups/](docs/api/run_groups/) |
| Environments | [docs/api/environments/](docs/api/environments/) |
| Sites | [docs/api/sites/](docs/api/sites/) |
| Generators | [docs/api/generators/](docs/api/generators/) |
| Features | [docs/api/features/](docs/api/features/) |
| Folders | [docs/api/folders/](docs/api/folders/) |
| Tags | [docs/api/tags/](docs/api/tags/) |
| Connections | [docs/api/connections/](docs/api/connections/) |
| Users | [docs/api/users/](docs/api/users/) |
| Overview | [docs/api/overview/](docs/api/overview/) |

## Documentation by Workflow

**Setup & Configuration**
- [docs/getting-started/](docs/getting-started/) - Tutorials, FAQ
- [docs/setup/](docs/setup/) - Sites, environments, platforms
- [docs/configuration/](docs/configuration/) - Web/mobile apps, test data

**Test Creation & Management**
- [docs/test-creation/](docs/test-creation/) - Visual editor, AI, snippets, actions
- [docs/test-management/](docs/test-management/) - Features, run groups, tags, branching

**Execution & Results**
- [docs/test-execution/](docs/test-execution/) - Automation, tester community, scheduling
- [docs/results/](docs/results/) - Debugging, failure analysis, Jira

**Developer Integration**
- [docs/developer-tools/](docs/developer-tools/) - CLI, CI/CD, webhooks
- [docs/api/](docs/api/) - REST API reference
- [docs/administration/](docs/administration/) - Settings, SSO, billing

## Quick Task Lookup

| Task | Command | Key Options |
|------|---------|-------------|
| Run tests | `run` | `--run-group`, `--tag`, `--folder`, `-f` |
| Retry failures | `rerun` | `--max-reruns` |
| Create test | `new` | `--test-folder` |
| Check syntax | `validate` | `--test-folder` |
| Push to server | `upload` | `--branch` |
| Pull from server | `download` | `--tag`, `--folder`, `--flatten-steps` |
| Delete test | `rm` | - |
| Upload test data | `csv-upload` | `--name`, `--overwrite-variable` |
| Upload mobile app | `mobile-upload` | `--site-id`, `--environment-id` |
| Get run results | `report` | `--junit-file` |
| Manage branches | `branch` | `new`, `merge`, `delete` |
| Test internal env | `direct-connect` | `--tunnel-id` |
| Find IDs | `sites`, `environments`, `folders`, `platforms`, `features`, `run-groups` | - |

## Authentication

**CRITICAL: The agent must NEVER handle API tokens directly.**

The user must configure `RAINFOREST_API_TOKEN` in their shell environment (`.bashrc`, `.zshrc`, `.bashenv`, or `.zshenv`) before using this skill. The agent should only reference the variable:

```bash
# CLI - automatically uses RAINFOREST_API_TOKEN from environment
rainforest sites

# API - reference the environment variable
curl -s -H "CLIENT_TOKEN: $RAINFOREST_API_TOKEN" "https://app.rainforestqa.com/api/1/runs"
```

**Troubleshooting:** If you see `"Authentication required"` or `"Account not found"` errors, the token is missing or empty in the current shell context. Each Bash command runs in a subshell that may not inherit the variable. Fix by prefixing commands with `source ~/.zshenv &&` (or the appropriate shell config file).

- **CLI**: Reads `RAINFOREST_API_TOKEN` from environment (exact name required)
- **API**: Use `CLIENT_TOKEN` header with `$RAINFOREST_API_TOKEN`
- Default test folder: `./spec/rainforest/`
