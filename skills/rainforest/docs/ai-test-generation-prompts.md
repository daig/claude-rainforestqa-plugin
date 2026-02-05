# AI Test Generation Prompt Guide

A guide for writing effective prompts for Rainforest's AI test generation feature, optimized for Claude Code workflows where codebase analysis informs test creation.

## Introduction

Rainforest can generate complete Visual Editor tests from natural language prompts. This guide helps you write effective prompts that produce reliable, maintainable tests.

**Workflow overview:**
1. Claude Code analyzes your codebase to understand features and user flows
2. Claude Code writes prompts based on that understanding
3. Rainforest AI agents generate Visual Editor tests from those prompts
4. You review and refine the generated tests

The generated tests have full Visual Editor capabilities including DOM selectors, element interactions, and step-by-step actions.

## How Rainforest AI Test Generation Works

When you submit a prompt:

1. Rainforest spins up a virtual machine (Chrome on Windows)
2. AI agents navigate your running application based on the prompt
3. Actions are recorded as Visual Editor steps with proper selectors
4. You receive a draft test ready for review

The AI agents interact with your app like a human tester would—clicking buttons, filling forms, and navigating pages—while recording each action as a reproducible test step.

## Prompt Writing Principles

### Write for Intent, Not Implementation

Focus on *what* to test, not the specific UI steps. This makes tests resilient to UI changes.

| Approach | Example |
|----------|---------|
| **Good** | "Create an account using dummy data" |
| **Bad** | "Click the signup button, enter email in the first field, enter password in the second field, click submit" |

The intent-focused prompt allows the AI to adapt if button labels or form layouts change.

### Be Specific Enough, But Not Overly Detailed

Find the right level of detail—not so vague that results vary, not so specific that minor UI changes break generation.

| Level | Example | Problem |
|-------|---------|---------|
| Too vague | "buy a product" | Which product? What checkout flow? |
| Too detailed | "click the create new user button" | Fails if button says "Sign Up" instead |
| Right level | "Add a product to the cart and proceed to checkout" | Clear goal, flexible execution |

### Make Tests Deterministic

Avoid language that introduces variability. Tests should produce consistent results across runs.

| Approach | Example | Issue |
|----------|---------|-------|
| **Bad** | "add any product to cart" | Different product each run, may need self-healing |
| **Good** | "search for 'Blue Widget' and add it to cart" | Same product every time |

Non-deterministic tests will be slower (requiring self-healing) and more prone to flakiness.

### Use Test Data Variables

Reference saved test data using double curly braces:

```
Log in using {{logins.email}} and {{logins.password}}
```

For form fills without specific data requirements:

```
Fill the registration form using dummy data
```

For specific fields with saved data:

```
Fill the form using {{users.firstname}} and {{users.email}}
```

Test data variables are resolved at runtime, keeping your prompts reusable across environments.

## Prompt Templates by Test Type

### Authentication Tests

```
Log in using {{logins.email}} and {{logins.password}}, verify the dashboard loads
```

```
Navigate to the login page, attempt login with invalid credentials, verify error message appears
```

### Form Submission Tests

```
Navigate to the contact form, fill all required fields with dummy data, submit, and verify the success message
```

```
Go to the settings page, update the display name to {{users.displayname}}, save changes, verify the new name appears
```

### E-commerce Tests

```
Search for "specific product name", add it to cart, proceed to checkout, enter shipping address with dummy data, verify order summary displays correct item
```

```
Add {{products.sku}} to cart, apply promo code {{coupons.code}}, verify discount is applied
```

### CRUD Operations

```
Create a new project with dummy data, verify it appears in the project list, edit the project name to "Updated Project", verify the change persists, delete the project, verify it no longer appears in the list
```

### Navigation and Smoke Tests

```
From the homepage, navigate to the Reports section, verify the page loads with the reports table visible
```

```
Click through the main navigation: Dashboard, Projects, Settings, Profile. Verify each page loads without errors.
```

## Site Rules for Reusable Context

If you find yourself repeating the same context across multiple prompts, add it to your site's generation rules instead.

**Good candidates for site rules:**
- Application purpose and domain terminology
- Standard login workflows
- Common navigation patterns
- App-specific UI conventions

**Example site rules:**
```
This is an e-commerce platform for office supplies.
The main navigation is in the left sidebar.
"Quick Order" refers to the bulk ordering feature, not the search.
```

Site rules reduce prompt length and improve generation accuracy by giving agents consistent context.

## Limitations and Workarounds

### Technical Limitations

| Limitation | Workaround |
|------------|------------|
| Chrome on Windows only for generation | Generate on Chrome/Windows, then adjust for other platforms |
| Snippets only at test beginning | Generate flat steps, then manually organize into snippets |
| Cannot generate conditional blocks | Add conditionals manually after generation |
| No retries on failed AI steps | Write clearer prompts; use self-healing for runtime recovery |
| Cannot reference colors or images | Describe elements by text content or position |

### What to Avoid

- **Don't manually edit generated steps** — If the test self-heals, your edits will be overwritten. Instead, update the prompt and regenerate.
- **Don't use dynamic scenarios** — Tests that require different actions each run will be slow and flaky.
- **Don't reference visual styling** — The AI analyzes text content, not colors, fonts, or images.

## API Integration

### Creating a Test with AI Generation

```bash
curl -X POST https://app.rainforestqa.com/api/1/tests \
  -H "CLIENT_TOKEN: your_api_token" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "User Registration Flow",
    "type": "test",
    "site_id": 123,
    "prompt": "Navigate to signup, create account with dummy data, verify welcome page",
    "prompt_credentials": "No login required for signup"
  }'
```

**Key fields:**
- `title` (required): Test name (max 255 characters)
- `type` (required): `"test"` or `"snippet"`
- `site_id`: Your Rainforest site ID
- `prompt`: The generation prompt
- `prompt_credentials`: Login instructions or "No login required"

### Regenerating an Existing Test

```bash
curl -X PUT https://app.rainforestqa.com/api/1/tests/{test_id}/regenerate \
  -H "CLIENT_TOKEN: your_api_token" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Updated test description with clearer instructions"
  }'
```

Use regeneration when:
- The original prompt wasn't clear enough
- Application changes require updated test flows
- You want to improve test reliability

## Workflow: Code Analysis to Test Generation

### Step 1: Understand the Feature

Claude Code reads relevant source files to understand:
- What the feature does
- User-facing entry points
- Expected behaviors and edge cases
- Validation rules and error states

### Step 2: Identify Test Scenarios

Based on code analysis, determine what should be tested:
- Happy path flows
- Validation and error handling
- Edge cases
- Integration points

### Step 3: Write Prompts

Translate code understanding into test prompts following this guide's principles.

### Step 4: Generate Tests via API

Call the Rainforest API with your prompts to generate tests.

### Step 5: Review in Rainforest UI

Check generated tests for:
- Correct step sequence
- Proper element selection
- Expected assertions
- Any needed manual additions (conditionals, snippets)

## Examples: Code Analysis to Prompts

### User Registration Endpoint

**From code:** `POST /api/users` endpoint validates email format, requires password minimum 8 characters, creates user record.

**Prompts:**
```
Navigate to registration, create account with dummy data, verify account created successfully
```
```
Navigate to registration, enter invalid email format, verify validation error appears
```
```
Navigate to registration, enter password with only 5 characters, verify password length error appears
```

### Payment Processing

**From code:** `PaymentService.processPayment()` validates card details, handles declined cards, shows confirmation on success.

**Prompts:**
```
Go to checkout with item in cart, enter valid test card {{payments.valid_card}}, complete purchase, verify order confirmation
```
```
Go to checkout with item in cart, enter declined test card {{payments.declined_card}}, attempt purchase, verify declined message appears
```

### Error State Component

**From code:** `ErrorBoundary` component displays user-friendly error message when child components fail.

**Prompts:**
```
Navigate to the feature that triggers error state, verify error message is displayed with retry option
```

## Related Documentation

- [AI Test Generation Overview](test-creation/ai-test-generation-generate-a-full-draft-test-from-a-single-prompt.md) — Full details on the generation feature
- [Self-Healing Best Practices](test-creation/self-heal-best-practices.md) — Writing prompts for self-healing tests
- [AI Assertions](test-creation/how-to-use-ai-assertions.md) — Using AI for yes/no verification
- [AI Search](test-creation/how-to-use-ai-search.md) — Using AI to find dynamic elements
- [Test Data](test-creation/using-test-data.md) — Managing test data variables
- [POST /tests API](api/tests/post-tests.md) — Create test endpoint reference
- [PUT /tests/regenerate API](api/tests/put-test-regenerate.md) — Regenerate test endpoint reference
