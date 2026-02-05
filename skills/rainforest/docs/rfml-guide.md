# RFML Usage Guide

This guide teaches you how to write effective RFML tests. It complements the [RFML Syntax Reference](rfml-reference.md), which covers the technical structure and available fields. This guide focuses on practical patterns, best practices, and real-world examples.

**Prerequisites**: Familiarity with Rainforest concepts (tests, steps, snippets, test data). For syntax details, see the [RFML Syntax Reference](rfml-reference.md).

## Table of Contents

1. [Introduction](#1-introduction)
2. [Project Setup](#2-project-setup)
3. [Writing Effective Steps](#3-writing-effective-steps)
4. [Test Data in Practice](#4-test-data-in-practice)
5. [Building with Snippets](#5-building-with-snippets)
6. [Working with Files](#6-working-with-files)
7. [Test Organization](#7-test-organization)
8. [CLI Workflows](#8-cli-workflows)
9. [Common Patterns](#9-common-patterns)
10. [Troubleshooting](#10-troubleshooting)
11. [Feature Limitations](#11-feature-limitations)
12. [Migrating from Visual Editor](#12-migrating-from-visual-editor)

---

## 1. Introduction

### When to Use RFML

RFML (Rainforest Markup Language) enables version-controlled test definitions that live alongside your codebase. Use RFML when you want:

- **Version control**: Track test changes in Git alongside code changes
- **Code review**: Include test updates in pull requests
- **CI/CD integration**: Automate test uploads and runs in pipelines
- **Bulk operations**: Edit multiple tests efficiently with text editors
- **Template-based creation**: Generate tests programmatically

### RFML vs. Visual Editor

| Approach | Best For |
|----------|----------|
| RFML | Teams with developer-led QA, CI/CD workflows, bulk test management |
| Visual Editor | Non-technical users, visual debugging, complex automation actions |

Both editors produce compatible tests. Choose based on your team's workflow and technical comfort level.

---

## 2. Project Setup

### Recommended Directory Structure

```
your-project/
├── spec/
│   └── rainforest/           # Default CLI folder
│       ├── snippets/         # Reusable snippets
│       │   ├── auth/
│       │   │   ├── login.rfml
│       │   │   └── logout.rfml
│       │   ├── navigation/
│       │   │   └── go_to_dashboard.rfml
│       │   └── checkout/
│       │       ├── add_to_cart.rfml
│       │       └── payment.rfml
│       ├── tests/            # Runnable tests
│       │   ├── smoke/
│       │   │   ├── homepage.rfml
│       │   │   └── login_flow.rfml
│       │   └── regression/
│       │       ├── checkout_flow.rfml
│       │       └── account_settings.rfml
│       └── assets/           # Screenshots and files
│           ├── screenshots/
│           └── downloads/
├── data/
│   └── rainforest/           # CSV files for dynamic data
│       ├── logins.csv
│       └── products.csv
└── .rainforest_run_id        # Auto-generated run ID file
```

### Git Workflow Considerations

**Include in version control:**
- All `.rfml` files
- Asset files (screenshots, test data files)
- CI/CD configuration

**Exclude from version control (add to `.gitignore`):**
```gitignore
.rainforest_run_id
```

### Local Development Workflow

1. **Create or edit** RFML files in your text editor
2. **Validate** syntax before uploading:
   ```bash
   rainforest validate
   ```
3. **Upload** to Rainforest:
   ```bash
   rainforest upload
   ```
4. **Run** tests:
   ```bash
   rainforest run --tag smoke
   ```

### CI/CD Integration

**GitHub Actions example:**
```yaml
name: Rainforest Tests
on:
  push:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Run Rainforest Tests
        uses: rainforestapp/github-action@v3
        with:
          token: ${{ secrets.RAINFOREST_API_TOKEN }}
          run_group_id: 12345
```

**CircleCI example:**
```yaml
version: 2.1
orbs:
  rainforest: rainforest-qa/rainforest@2

workflows:
  test:
    jobs:
      - rainforest/run:
          token: RAINFOREST_API_TOKEN
          run_group_id: "12345"
```

---

## 3. Writing Effective Steps

### Step Design Principles

Each RFML step has two parts:
1. **Action line**: What the tester should do
2. **Question line**: What to verify (must contain `?`)

```
Click the "Sign In" button in the upper-right corner.
Does the login form appear?
```

### Keep It Simple

Write for someone seeing your app for the first time. Avoid jargon, technical terms, and assumptions about prior knowledge.

**Too complex:**
```
Navigate to the SPA's authentication module and trigger the OAuth2 PKCE flow.
Is the IdP redirect successful?
```

**Better:**
```
Click the "Sign In" button on the homepage.
Do you see a login form with email and password fields?
```

### Keep It Short

- **Tests**: 20 steps or fewer
- **Instructions**: 300 characters or fewer per action
- **Single focus**: One action per step, one verification per question

**Too long:**
```
Click the shopping cart icon in the header, then scroll down to view all items,
verify the quantities are correct, click the "Proceed to Checkout" button,
and wait for the checkout page to load completely.
Does the checkout page show your items?
```

**Better:**
```
Click the shopping cart icon in the header.
Does the cart dropdown show your items?

Click the "Proceed to Checkout" button.
Does the checkout page load with your cart items?
```

### Using Quoted Text for Exact Matches

Testers match **exactly** what appears in quotes. Use quotes when precision matters:

```
Click the "Log In" button.
Does the page title show "Welcome Back"?
```

**Caution**: Testers fail tests when quoted text doesn't match exactly:
- `"Login"` vs `"Log In"` - different
- `"Submit."` - period is part of the match
- `"password1"` vs `"password1."` - punctuation matters

**When to avoid quotes**: When you want flexibility in what the tester looks for:
```
Click the submit button.           # Tester finds any submit button
Click the "Submit" button.         # Tester looks for exactly "Submit"
```

### Question Phrasing

Questions must:
- Contain a `?` character
- Be answerable with Yes/No
- Verify a specific, observable outcome

**Good questions:**
```
Is the dashboard page displayed?
Does the success message show "Order confirmed"?
Are there at least 3 items in the search results?
```

**Bad questions:**
```
Did it work?                       # Too vague
Is everything correct?             # Unmeasurable
Do you see the page?               # Which page?
```

### Underscore Placeholder in Quotes

Use underscore (`_`) in quoted text as a wildcard that testers ignore:

```
Verify the order confirmation shows "Order #_".
Does the confirmation message appear?
```

This matches "Order #12345", "Order #98765", etc.

---

## 4. Test Data in Practice

Test data lets you inject dynamic values into steps. RFML supports several types, each suited to different scenarios.

### 4.1 Static Data

Static data stores single values shared across tests. Define once, use everywhere.

**Common use cases:**
- Test environment URLs
- Test credit card numbers
- Feature flags
- API keys for test environments

**Setup**: Create static data in Rainforest Settings > Test Data > Static Data.

**RFML usage:**
```
#! checkout_test
# title: Credit Card Checkout
# start_uri: /checkout
# type: test

Enter "{{credit_cards.test_visa}}" in the card number field.
Is the card number accepted?

Enter "{{credit_cards.test_cvv}}" in the CVV field.
Is the CVV field populated?
```

**Naming conventions:**
- Use descriptive group names: `credit_cards`, `test_urls`, `feature_flags`
- Use clear field names: `test_visa`, `staging_url`, `enable_dark_mode`

### 4.2 Dynamic Data (CSV)

Dynamic data provides unique values per test execution from CSV files. Essential for parallel test runs that need isolated data.

**When to use:**
- Login credentials (each test gets unique account)
- Product data for checkout tests
- User profiles for registration tests

**CSV file structure:**
```csv
email,password,username
user1@test.com,Pass123!,testuser1
user2@test.com,Pass456!,testuser2
user3@test.com,Pass789!,testuser3
```

**Calculating required rows:**

For **automation** runs:
```
(Tests × Browsers × Retries) × 2 automation agents
```

For **tester community** runs:
```
(Tests × Browsers) × 6 testers
```

**Example calculation:**
- 5 tests using login data
- 3 browsers (Chrome, Firefox, Safari)
- Automation with 2 retries

```
(5 × 3 × 2) × 2 = 60 rows minimum
```

**Uploading CSV data:**
```bash
rainforest csv-upload --name logins data/rainforest/logins.csv
```

To update existing data:
```bash
rainforest csv-upload --name logins --overwrite data/rainforest/logins.csv
```

**RFML usage:**
```
#! login_test
# title: User Login Flow
# start_uri: /login
# type: test

Enter "{{logins.email}}" in the email field.
Is the email field populated?

Enter "{{logins.password}}" in the password field.
Is the password field populated?

Click the "Sign In" button.
Does the dashboard show "Welcome, {{logins.username}}"?
```

### 4.3 Built-in Random Data

Rainforest provides random data generators for common scenarios. Values are unique per test run.

**Personal information:**
```
Enter "{{random.first_name}}" in the first name field.
Is the first name field populated?

Enter "{{random.last_name}}" in the last name field.
Is the last name field populated?

Enter "{{random.email}}" in the email field.
Is a valid email address shown?
```

**Address information:**
```
Enter "{{random.address_line1}}" in the street address field.
Enter "{{random.address_city}}" in the city field.
Enter "{{random.address_state}}" in the state field.
Enter "{{random.address_zip5}}" in the ZIP code field.
Are all address fields populated?
```

**Creating unique identifiers:**

Concatenate variables for unique values:
```
Enter "{{random.first_name}}{{random.address_zip5}}" in the username field.
Is the username field showing something like "Alice94104"?
```

**Complete variable list:**

| Variable | Example Output |
|----------|----------------|
| `{{random.email}}` | `abc123@e.rainforestqa.com` |
| `{{random.inbox}}` | URL to email inbox |
| `{{random.first_name}}` | `Alice` |
| `{{random.last_name}}` | `Smith` |
| `{{random.full_name}}` | `Alice Smith` |
| `{{random.password}}` | `yGehSMZt` |
| `{{random.number}}` | `848598698` |
| `{{random.phone_number}}` | `415-555-1212` |
| `{{random.address_line1}}` | `123 Main St` |
| `{{random.address_line2}}` | `Apt. 992` |
| `{{random.address_city}}` | `San Francisco` |
| `{{random.address_state}}` | `California` |
| `{{random.address_zip}}` | `94104-0231` |
| `{{random.address_zip5}}` | `94104` |
| `{{random.address_country}}` | `United States` |
| `{{random.ssn}}` | `306-18-8104` |
| `{{random.company}}` | `Schoen, LLC` |
| `{{random.image}}` | URL to random image |

**Note:** `phone_number`, `address_state`, `address_zip`, `address_zip5`, and `ssn` are US-specific.

### 4.4 Date/Time Data

Date/time variables generate values based on when the test runs. All times are **UTC-based**.

**Built-in formats:**
```
Enter "{{date_time.mm_dd_yyyy}}" in the date field.
Is today's date shown in MM/DD/YYYY format?

Enter "{{date_time.tomorrow_yyyymmdd}}" in the booking date field.
Is tomorrow's date displayed?
```

**Available date/time variables:**

| Variable | Format | Example |
|----------|--------|---------|
| `{{date_time.now}}` | ISO 8601 | `2022-03-29T15:11:30+00:00` |
| `{{date_time.mm_dd_yyyy}}` | MM/DD/YYYY | `03/29/2022` |
| `{{date_time.yyyymmdd}}` | YYYYMMDD | `20220329` |
| `{{date_time.hhmm}}` | HHMM (24hr UTC) | `1511` |
| `{{date_time.hhmmss}}` | HHMMSS (24hr UTC) | `151130` |
| `{{date_time.week_ago_yyyymmdd}}` | YYYYMMDD | `20220322` |
| `{{date_time.tomorrow_yyyymmdd}}` | YYYYMMDD | `20220330` |
| `{{date_time.a_week_today_yyyymmdd}}` | YYYYMMDD | `20220405` |
| `{{date_time.a_month_today_yyyymmdd}}` | YYYYMMDD | `20220429` |

**Custom date formats:**

Use Ruby strftime patterns for custom formats:
```
Enter "{{date_time.now(%d/%m/%Y)}}" in the date field.
Is the date shown as DD/MM/YYYY?

Enter "{{date_time.now(%B %d, %Y)}}" in the date field.
Is the date shown as "March 29, 2022"?
```

Common format codes:
- `%Y` - 4-digit year (2022)
- `%y` - 2-digit year (22)
- `%m` - Month (01-12)
- `%d` - Day (01-31)
- `%B` - Full month name (March)
- `%b` - Abbreviated month (Mar)
- `%H` - Hour 24hr (00-23)
- `%I` - Hour 12hr (01-12)
- `%M` - Minute (00-59)
- `%S` - Second (00-59)

**Booking system example:**
```
#! booking_test
# title: Book Future Appointment
# start_uri: /appointments/new
# type: test

Click the date picker for appointment date.
Does a calendar appear?

Select "{{date_time.a_week_today_yyyymmdd(%m/%d/%Y)}}" as the appointment date.
Is a date one week from today selected?

Select "10:00 AM" from the time dropdown.
Is "10:00 AM" selected?

Click "Book Appointment".
Does the confirmation show your appointment for {{date_time.a_week_today_yyyymmdd(%B %d, %Y)}} at 10:00 AM?
```

### 4.5 SMS Testing

Rainforest provides SMS numbers for testing text message functionality.

**Key variables:**
- `{{sms.number}}` - Phone number (format: +1NNNNNNNNNN)
- `{{sms.inbox}}` - URL to view received messages

**Limitation:** Only **one** `{{sms.number}}` per test.

**SMS verification workflow:**
```
#! sms_verification_test
# title: SMS 2FA Verification
# start_uri: /account/security
# type: test

Click "Enable SMS Verification".
Does a phone number input appear?

Enter "{{sms.number}}" in the phone number field. Remove the "+1" if needed for 10-digit format.
Is the phone number entered?

Click "Send Verification Code".
Does a confirmation message appear?

Open a new browser tab and navigate to "{{sms.inbox}}".
Do you see the SMS inbox?

Find the most recent message and note the verification code.
Is there a verification code in the message?

Return to the previous tab and enter the verification code.
Is the code entered?

Click "Verify".
Does a success message confirm SMS verification is enabled?
```

### 4.6 Conditional/Environmental Data

Use environment-specific data when tests run against different environments (staging, production, etc.).

**CSV structure with environment IDs:**
```csv
email_557,password_557,email_558,password_558
staging-user@test.com,StagingPass123,prod-user@test.com,ProdPass456
staging-admin@test.com,StagingAdmin123,prod-admin@test.com,ProdAdmin456
```

Column headers include environment IDs (557 = staging, 558 = production).

**Finding environment IDs:**
1. Go to Settings > Sites in Rainforest
2. Click an environment to see its ID

**RFML usage with nested placeholders:**
```
#! env_aware_login
# title: Environment-Aware Login
# start_uri: /login
# type: test

Enter "{{logins.email_{{rainforest.environment_id}}}}" in the email field.
Is the environment-specific email entered?

Enter "{{logins.password_{{rainforest.environment_id}}}}" in the password field.
Is the environment-specific password entered?

Click "Sign In".
Is the login successful?
```

When run on environment 557, this resolves to:
```
Enter "{{logins.email_557}}" → "staging-user@test.com"
```

When run on environment 558:
```
Enter "{{logins.email_558}}" → "prod-user@test.com"
```

**Rainforest environment variables:**

| Variable | Description |
|----------|-------------|
| `{{rainforest.environment_id}}` | Current environment ID |
| `{{rainforest.url_base}}` | Base URL of test's start_uri |
| `{{rainforest.test_id}}` | Current test ID |

---

## 5. Building with Snippets

Snippets are reusable step sequences that you embed in tests. They reduce duplication and simplify maintenance.

### 5.1 Snippet Design Strategy

**When to create a snippet:**
- Steps appear in 3+ tests
- Steps represent a complete user action (login, add to cart)
- Steps are likely to change together

**When to use inline steps:**
- Steps are test-specific
- Steps vary slightly between tests
- Only used in 1-2 tests

**Granularity guidelines:**

Too granular (avoid):
```
#! click_button
# type: snippet
Click the button.
Did it click?
```

Too broad (avoid):
```
#! entire_checkout
# type: snippet
# (50 steps covering everything)
```

Right-sized:
```
#! login_flow
# type: snippet
# (3-5 steps for complete login)

#! add_to_cart
# type: snippet
# (2-3 steps for adding an item)

#! enter_payment
# type: snippet
# (4-5 steps for payment entry)
```

### 5.2 Snippet Hierarchy

Organize snippets by domain:

```
snippets/
├── auth/
│   ├── login.rfml
│   ├── logout.rfml
│   ├── register.rfml
│   └── forgot_password.rfml
├── navigation/
│   ├── go_to_dashboard.rfml
│   ├── go_to_settings.rfml
│   └── go_to_profile.rfml
├── checkout/
│   ├── add_to_cart.rfml
│   ├── view_cart.rfml
│   ├── enter_shipping.rfml
│   └── enter_payment.rfml
└── common/
    ├── accept_cookies.rfml
    └── close_popup.rfml
```

**Nesting snippets:**

Snippets can embed other snippets:
```
#! full_checkout
# title: Complete Checkout Flow
# start_uri: /cart
# type: snippet

- view_cart

- enter_shipping

- enter_payment

Click "Place Order".
Does the order confirmation appear?
```

**Avoiding circular dependencies:**

Invalid - circular reference:
```
#! snippet_a
- snippet_b

#! snippet_b
- snippet_a    # ERROR: Creates infinite loop
```

Rainforest validates this during upload and rejects circular dependencies.

### 5.3 Redirect Behavior

By default, embedding a snippet navigates to that snippet's `start_uri`. Control this with the `redirect` directive.

**Default behavior (redirect: true):**
```
#! dashboard_test
# start_uri: /dashboard
# type: test

- login_snippet    # Navigates to /login (snippet's start_uri)

Click "Settings".
Does the settings page load?
```

**Disable redirect when:**
- You're already on the right page
- The snippet should continue from current state
- Navigation would disrupt the flow

```
#! profile_update_test
# start_uri: /login
# type: test

- login_snippet    # Navigates to /login, logs in, ends on dashboard

# redirect: false
- go_to_profile    # Continues from dashboard, doesn't redirect

Update the bio field.
Is the bio saved?
```

**Pattern - Login snippet with redirect disabled:**
```
#! authenticated_test
# title: Test After Login
# start_uri: /
# type: test

Navigate to the login page by clicking "Sign In".
Does the login form appear?

# redirect: false
- login_snippet    # Execute login steps without navigating away

You should now be on the dashboard.
Does the dashboard display your account info?
```

### 5.4 Snippet Maintenance

**Impact of snippet changes:**

When you modify a snippet:
1. All tests using that snippet inherit the changes
2. No need to update individual tests
3. One change propagates everywhere

**Testing snippet changes in isolation:**

1. Create a test-only wrapper:
```
#! test_login_snippet
# title: [TEST] Login Snippet Verification
# start_uri: /login
# type: test
# execute: false

- login_snippet

Verify you're logged in.
Is the dashboard visible?
```

2. Run the wrapper to verify snippet works:
```bash
rainforest run --force-execute spec/rainforest/tests/test_login_snippet.rfml
```

**Before/after snippet updates:**
1. Run tests using the snippet
2. Note current behavior
3. Update the snippet
4. Upload: `rainforest upload`
5. Re-run tests
6. Verify behavior matches expectations

---

## 6. Working with Files

### 6.1 File Organization

```
spec/rainforest/
├── assets/
│   ├── screenshots/
│   │   ├── dashboard_expected.png
│   │   ├── login_form.png
│   │   └── checkout_summary.png
│   └── downloads/
│       ├── test_import.csv
│       ├── sample_document.pdf
│       └── test_image.jpg
├── snippets/
└── tests/
```

**Naming conventions:**
- Use descriptive names: `dashboard_expected.png`, not `1.png`
- Include context: `checkout_step3_payment.png`
- Use lowercase with underscores: `login_form.png`

**Version control considerations:**
- Keep assets small (< 1MB each)
- Consider `.gitattributes` for binary files:
  ```
  *.png binary
  *.jpg binary
  *.pdf binary
  ```

### 6.2 Screenshots

**Syntax:**
```
{{ file.screenshot(./relative/path/to/image.png) }}
```

**Supported formats:** `.png`, `.jpg`, `.jpeg`, `.gif`

**Example usage:**
```
#! visual_verification_test
# title: Dashboard Visual Verification
# start_uri: /dashboard
# type: test

Compare the dashboard to {{ file.screenshot(./assets/screenshots/dashboard_expected.png) }}.
Does the dashboard match the expected layout?

Verify the sidebar matches {{ file.screenshot(./assets/screenshots/sidebar.png) }}.
Does the sidebar appear correctly?
```

**When to use screenshots:**
- Visual verification of complex UI elements
- Showing location of hard-to-describe elements
- Documenting expected appearance after actions

**When to use text descriptions:**
- Simple, clearly-labeled UI elements
- Dynamic content that changes
- When text is sufficient ("Click the blue Submit button")

**Updating screenshots when UI changes:**
1. Take new screenshot of updated UI
2. Replace file at same path
3. Commit and upload
4. Test inherits new screenshot automatically

### 6.3 Downloadable Files

**Syntax:**
```
{{ file.download(./relative/path/to/file.ext) }}
```

**Supported formats:** Any file type

**Example usage:**
```
#! file_upload_test
# title: CSV Import Test
# start_uri: /settings/import
# type: test

Download {{ file.download(./assets/downloads/test_import.csv) }} to your computer.
Was the file downloaded?

Click "Choose File" and select the downloaded CSV file.
Is the file selected?

Click "Import".
Does the success message show "10 records imported"?
```

**Making images downloadable:**

By default, images render inline. Force download behavior:
```
Download the test image from {{ file.download(./assets/downloads/test_image.png, test_image.png) }}.
Was the image file downloaded?
```

---

## 7. Test Organization

### 7.1 Tagging Strategy

Tags enable filtering and grouping tests for targeted runs.

**RFML syntax:**
```
# tags: smoke, login, critical
```

**Tag naming conventions:**
- Use lowercase: `smoke`, not `Smoke`
- Use hyphens for multi-word: `user-registration`
- Be consistent across tests

**Recommended tag categories:**

| Category | Examples | Purpose |
|----------|----------|---------|
| Suite type | `smoke`, `regression`, `sanity` | Run frequency/scope |
| Feature area | `auth`, `checkout`, `search` | Functional grouping |
| Priority | `critical`, `high-priority` | Importance (supplement priority field) |
| Team | `team-payments`, `team-frontend` | Ownership |
| Special | `slow`, `flaky`, `manual-review` | Execution characteristics |

**Combining tags in runs:**
```bash
# Run smoke tests
rainforest run --tag smoke

# Run smoke AND login tests (intersection)
rainforest run --tag smoke --tag login

# Run all checkout tests
rainforest run --tag checkout
```

### 7.2 State Management

**States:**

| State | Description | Use Case |
|-------|-------------|----------|
| `enabled` | Included in run groups, available for runs | Production-ready tests |
| `disabled` | Excluded from automated runs | Temporarily broken tests |
| `draft` | Work in progress | Tests under development |

**RFML syntax:**
```
# state: enabled
# state: disabled
# state: draft
```

**Workflow: Draft → Enabled → Disabled**

1. **Create as draft:**
   ```
   # state: draft
   ```
2. **Promote to enabled after validation:**
   ```
   # state: enabled
   ```
3. **Disable when needs fixes:**
   ```
   # state: disabled
   ```

### 7.3 Using `execute: false`

The `execute` field controls whether a test runs when using `rainforest run -f`.

```
# execute: false
```

**Use cases:**

1. **Reference tests**: Tests you want to store but not run automatically
2. **Deprecated tests**: Keep for historical reference
3. **Template tests**: Patterns for creating new tests

**Running tests with `execute: false`:**
```bash
rainforest run --force-execute path/to/test.rfml
```

### 7.4 Priority Levels

Priorities help organize and filter tests by importance.

```
# priority: P1
# priority: P2
# priority: P3
```

**Priority guidelines:**

| Priority | Use For | Run Frequency |
|----------|---------|---------------|
| P1 | Critical paths, revenue-impacting flows | Every deploy |
| P2 | Important features, common user journeys | Daily/PR merges |
| P3 | Edge cases, nice-to-have coverage | Weekly/releases |

---

## 8. CLI Workflows

### 8.1 Creating Tests

**Scaffold a new test:**
```bash
rainforest new my_new_test
```

Creates `./spec/rainforest/my_new_test.rfml` with template:
```
#! my_new_test
# title: My New Test
# start_uri: /
# type: test

Replace with your action.
Replace with your question?
```

**Custom folder:**
```bash
rainforest new --test-folder ./tests/rainforest checkout_flow
```

### 8.2 Local Development Cycle

**Basic cycle:**
```bash
# 1. Edit tests in your editor
vim spec/rainforest/tests/login.rfml

# 2. Validate syntax
rainforest validate

# 3. Upload to Rainforest
rainforest upload

# 4. Run tests
rainforest run --tag smoke
```

**Validate specific file:**
```bash
rainforest validate spec/rainforest/tests/login.rfml
```

**Upload specific file:**
```bash
rainforest upload spec/rainforest/tests/login.rfml
```

### 8.3 Running Tests

**Run by tag:**
```bash
rainforest run --tag smoke
```

**Run specific RFML files:**
```bash
rainforest run -f spec/rainforest/tests/login.rfml
rainforest run -f spec/rainforest/tests/  # All tests in folder
```

**Run by various filters:**
```bash
# By folder/saved filter
rainforest run --folder 123

# By feature
rainforest run --feature 456

# By run group
rainforest run --run-group 789

# By site
rainforest run --site 101

# Combine filters
rainforest run --tag smoke --site 101
```

**Execution options:**
```bash
# Run with specific execution method
rainforest run --tag smoke --execution-method automation

# Cancel conflicting runs
rainforest run --tag smoke --conflict cancel

# Exit on first failure
rainforest run --tag smoke --fail-fast

# Run in background
rainforest run --tag smoke --background
```

**JUnit output for CI:**
```bash
rainforest run --tag smoke --junit-file results.xml
```

### 8.4 Branch Management

Rainforest supports branches for testing updates before merging to main.

**Create a feature branch:**
```bash
rainforest branch new feature-new-checkout
```

**Upload to branch:**
```bash
rainforest upload --branch feature-new-checkout
```

**Run tests on branch:**
```bash
rainforest run --tag checkout --branch feature-new-checkout
```

**Merge to main:**
```bash
rainforest branch merge feature-new-checkout
```

**Delete branch:**
```bash
rainforest branch delete feature-new-checkout
```

**Branch workflow example:**
```bash
# 1. Create branch for new feature
rainforest branch new update-login-flow

# 2. Make changes locally, then upload
rainforest upload --branch update-login-flow

# 3. Test changes
rainforest run --tag login --branch update-login-flow

# 4. If tests pass, merge
rainforest branch merge update-login-flow
```

---

## 9. Common Patterns

### 9.1 Authentication Flow

**Login snippet:**
```
#! login_snippet
# title: Standard Login
# start_uri: /login
# type: snippet

Enter "{{logins.email}}" in the email field.
Is the email entered?

Enter "{{logins.password}}" in the password field.
Is the password field filled (shown as dots)?

Click the "Sign In" button.
Are you redirected to the dashboard?
```

**Test using login snippet:**
```
#! dashboard_test
# title: Dashboard After Login
# start_uri: /login
# type: test
# tags: smoke, dashboard

- login_snippet

Verify the dashboard shows "Welcome back, {{logins.username}}".
Does the welcome message appear?

Click the notification bell icon.
Does a notifications panel open?
```

### 9.2 Form Submission

**Multi-field form with validation:**
```
#! contact_form_test
# title: Contact Form Submission
# start_uri: /contact
# type: test
# tags: regression, forms

Enter "{{random.full_name}}" in the "Full Name" field.
Is the name entered?

Enter "{{random.email}}" in the "Email" field.
Is a valid email shown?

Enter "{{random.phone_number}}" in the "Phone" field.
Is the phone number entered?

Select "Sales Inquiry" from the "Subject" dropdown.
Is "Sales Inquiry" selected?

Enter "This is a test message for the contact form." in the "Message" textarea.
Is the message entered?

Click the "Submit" button.
Does a success message show "Thank you for your message"?

Check your email inbox at "{{random.inbox}}".
Did you receive a confirmation email?
```

**Form validation error scenario:**
```
#! form_validation_test
# title: Contact Form Validation
# start_uri: /contact
# type: test
# tags: regression, forms, validation

Leave all fields empty and click "Submit".
Does an error message appear for the required fields?

Enter "invalid-email" in the "Email" field and click "Submit".
Does an error message say "Please enter a valid email address"?

Enter "{{random.email}}" in the "Email" field.
Does the email error disappear?
```

### 9.3 E-commerce Checkout

**Add to cart snippet:**
```
#! add_to_cart
# title: Add Item to Cart
# start_uri: /products
# type: snippet

Click on the first product in the product grid.
Does the product detail page load?

Click the "Add to Cart" button.
Does a confirmation show "Item added to cart"?

Verify the cart icon shows "1" item.
Does the cart count update?
```

**Payment snippet:**
```
#! enter_payment
# title: Enter Payment Details
# start_uri: /checkout/payment
# type: snippet

Enter "{{credit_cards.test_visa}}" in the card number field.
Is the card number entered?

Enter "{{credit_cards.test_exp}}" in the expiration field.
Is the expiration date entered?

Enter "{{credit_cards.test_cvv}}" in the CVV field.
Is the CVV entered?

Enter "{{random.full_name}}" in the name on card field.
Is the cardholder name entered?
```

**Complete checkout test:**
```
#! full_checkout_test
# title: Complete Checkout Flow
# start_uri: /products
# type: test
# tags: smoke, checkout, critical
# priority: P1

- add_to_cart

Click the cart icon.
Does the cart sidebar or page open?

Click "Proceed to Checkout".
Does the checkout page load?

Enter "{{random.email}}" in the email field.
Is the email entered?

Enter "{{random.address_line1}}" in the street address field.
Enter "{{random.address_city}}" in the city field.
Enter "{{random.address_state}}" in the state field.
Enter "{{random.address_zip5}}" in the ZIP code field.
Are all shipping address fields populated?

Click "Continue to Payment".
Does the payment section appear?

# redirect: false
- enter_payment

Click "Place Order".
Does the order confirmation page show "Order Confirmed"?

Note the order number displayed.
Is an order number shown (e.g., "Order #12345")?
```

### 9.4 2FA/SMS Verification

**Email 2FA pattern:**
```
#! email_2fa_test
# title: Login with Email 2FA
# start_uri: /login
# type: test
# tags: security, 2fa

Enter "{{logins.email}}" in the email field.
Enter "{{logins.password}}" in the password field.
Is the login form filled?

Click "Sign In".
Does a message say "Verification code sent to your email"?

Open a new tab and navigate to the email inbox for this account.
Do you see the inbox?

Find the email from the application with the subject containing "Verification".
Is there a recent verification email?

Note the 6-digit verification code in the email.
Can you see the verification code?

Return to the login tab and enter the verification code.
Is the code entered?

Click "Verify".
Are you successfully logged in and see the dashboard?
```

**SMS 2FA pattern:**
```
#! sms_2fa_test
# title: SMS Verification Setup
# start_uri: /settings/security
# type: test
# tags: security, 2fa, sms

# redirect: false
- login_snippet

Click "Enable Two-Factor Authentication".
Does a 2FA setup modal appear?

Select "SMS" as the verification method.
Is SMS selected?

Enter "{{sms.number}}" in the phone number field.
Is the phone number entered?

Click "Send Code".
Does a message confirm the code was sent?

In a new tab, navigate to "{{sms.inbox}}".
Do you see the SMS inbox?

Find the message with the verification code and note it.
Is there a verification code?

Return to the settings tab and enter the verification code.
Is the code entered?

Click "Verify and Enable".
Does a success message confirm 2FA is enabled?
```

**Base32 OTP for TOTP apps:**
```
#! totp_login_test
# title: Login with Authenticator App
# start_uri: /login
# type: test
# tags: security, 2fa, totp

Enter "{{logins.email}}" in the email field.
Enter "{{logins.password}}" in the password field.
Click "Sign In".
Does a field appear asking for your authenticator code?

Enter "{{ rainforest.otp({{otp_secrets.user1_secret}}) }}" in the code field.
Is a 6-digit code entered?

Click "Verify".
Are you successfully logged into the dashboard?
```

---

## 10. Troubleshooting

### Validation Errors

| Error | Cause | Solution |
|-------|-------|----------|
| Missing RFML ID | First line isn't `#! <id>` | Add `#! unique_id` as first line |
| Duplicate RFML ID | ID exists in another test | Use unique ID per test |
| Missing required field | `title`, `start_uri`, or `type` missing | Add all required metadata fields |
| Invalid type | `type` isn't `test` or `snippet` | Use `# type: test` or `# type: snippet` |
| No steps | Test has no action/question pairs | Add at least one step |
| Missing question mark | Question line has no `?` | Ensure every question ends with `?` |
| Invalid embedded test | Referenced RFML ID doesn't exist | Upload snippet first, or fix ID |
| Circular embedding | Snippet references itself | Remove circular reference |

### Data Insufficiency Errors

**Symptoms:**
- Test fails with "test data exhausted"
- Tests queue indefinitely

**Solutions:**

1. **Calculate required rows:**
   ```
   Automation: (tests × browsers × retries) × 2
   Community:  (tests × browsers) × 6
   ```

2. **Add more rows to CSV:**
   ```bash
   # Update existing variable
   rainforest csv-upload --name logins --overwrite data/logins_expanded.csv
   ```

3. **Check for reusable data settings:**
   - Reusable data can cause queuing
   - Prefer adding more rows over marking data reusable

### Upload Errors

**File not found:**
```
Error: Could not find file ./assets/screenshot.png
```
- Check path is relative to RFML file
- Verify file exists
- Check file name case sensitivity

**Embedded test not found:**
```
Error: Referenced test 'login_snippet' not found
```
- Upload snippets before tests that use them
- Verify snippet RFML ID matches reference
- Check for typos in snippet ID

### Run Errors

**No tests matched:**
```bash
rainforest run --tag nonexistent
# Error: No tests found matching criteria
```
- Verify tag exists and is spelled correctly
- Check test state (disabled tests excluded)
- Use `run --tag` without arguments to see available tags

**Platform errors:**
```
Error: Platform 'chrome_hd' not available
```
- List available platforms: `rainforest platforms`
- Use platform IDs, not names: `# platforms: 1001, 1002`

---

## 11. Feature Limitations

Some Rainforest features are only available in the Visual Editor.

### Conditional Blocks (Visual Editor Only)

Conditional blocks execute steps only if a condition is met. **Not available in RFML.**

**Visual Editor capability:**
- If element visible/not visible, execute steps
- Useful for handling popups, variable states

**RFML workaround - separate tests:**
```
#! test_with_popup
# title: Test Assuming Popup Appears
# type: test

Close the popup if it appears.
Is the popup closed or not present?

# ... rest of test
```

**RFML workaround - snippet variants:**
```
#! login_with_popup
# type: snippet
Close the cookie consent popup if present.
...

#! login_no_popup
# type: snippet
# (standard login, no popup handling)
...
```

### Visual Editor-Only Actions

These require the Visual Editor:
- AI-powered element finding (AI Actions)
- Drag-and-drop recordings
- Complex mouse interactions
- Conditional step execution

### Workarounds for Visual Editor Features

| Feature | RFML Alternative |
|---------|------------------|
| Conditional blocks | Multiple test variants, graceful step wording |
| AI element matching | Specific element descriptions, screenshots |
| Drag and drop | Text instructions for tester |
| DOM selectors | Not applicable (RFML is tester-instruction based) |

---

## 12. Migrating from Visual Editor

This section covers migrating existing tests from the Visual Editor to RFML files for version control and CLI-based workflows.

### 12.1 Migration Overview

**Why migrate to RFML:**
- **Version control**: Track test changes in Git alongside code changes
- **Code review**: Include test updates in pull requests
- **CI/CD integration**: Automate test management in deployment pipelines
- **Bulk editing**: Edit multiple tests efficiently with text editors
- **Collaboration**: Use familiar developer workflows for test maintenance

**What's preserved during export:**
- Step instructions and questions
- Test data variable references
- Tags and metadata (title, start_uri, priority, state)
- Snippet/embedded test references
- File references (screenshots, downloads)

**What's NOT preserved:**
- Conditional blocks (Visual Editor only)
- AI-powered element matching
- DOM-based selectors
- Complex automation actions (drag-and-drop recordings)

**Hybrid approach**: You don't have to migrate everything. Keep tests with Visual Editor-only features in the web UI, and manage simpler tests via RFML. Both can coexist.

### 12.2 Exporting Tests with `rainforest download`

The `rainforest download` command exports tests from Rainforest as RFML files.

**Basic export (all tests):**
```bash
rainforest download
```

**File naming convention:**

Files are named `{PADDED_TEST_ID}_{SANITIZED_TITLE}.rfml`:
- Test ID zero-padded to 10 digits
- Title lowercased, truncated to 30 characters
- Non-alphanumeric characters replaced with underscores

Example: Test #12345 "User Login Flow" → `0000012345_user_login_flow.rfml`

**Output directory:**

By default, files are saved to `./spec/rainforest/`. Use `--test-folder` to specify a different location:
```bash
rainforest download --test-folder ./tests/rainforest/
```

**The `--flatten-steps` option:**

By default, embedded tests appear as references (`- snippet_id`). Use `--flatten-steps` to inline all steps:

```bash
# Preserve snippet references (default)
rainforest download

# Inline all steps for self-contained files
rainforest download --flatten-steps
```

Use `--flatten-steps` when you want to see the complete test flow without following references. Keep references when you want to maintain modular structure.

### 12.3 Export Workflow Examples

**Export all tests:**
```bash
rainforest download
```

**Export by tag:**
```bash
# Export smoke tests
rainforest download --tag smoke

# Export tests with multiple tags (AND logic)
rainforest download --tag smoke --tag checkout
```

**Export by organizational unit:**
```bash
# By feature
rainforest download --feature-id 123

# By site
rainforest download --site-id 456

# By smart folder
rainforest download --folder-id 789

# By run group
rainforest download --run-group-id 101
```

**Export specific tests by ID:**
```bash
# Download specific tests (filtering flags are ignored)
rainforest download 12345 67890

# Use numeric test IDs from the dashboard, not RFML IDs
```

**Export to custom directory:**
```bash
rainforest download --test-folder ./my-tests/
```

**Combine filters:**
```bash
# Export smoke tests for a specific site
rainforest download --tag smoke --site-id 456
```

### 12.4 Post-Export Organization

After downloading, reorganize files into a maintainable structure.

**Recommended reorganization:**

```
spec/rainforest/
├── snippets/           # Move reusable snippets here
│   ├── auth/
│   │   └── login.rfml
│   └── checkout/
│       └── add_to_cart.rfml
├── tests/              # Move runnable tests here
│   ├── smoke/
│   │   └── homepage.rfml
│   └── regression/
│       └── checkout_flow.rfml
└── assets/             # Create for screenshots/files
    ├── screenshots/
    └── downloads/
```

**Identifying snippets vs tests:**

Look at the `# type:` field in downloaded files:
- `# type: test` → Move to `tests/` directory
- `# type: snippet` → Move to `snippets/` directory

**Handling embedded test references:**

Downloaded tests reference snippets by RFML ID:
```
- login_snippet
```

Ensure referenced snippets are also downloaded. If using `--flatten-steps`, references become inline steps and snippets aren't needed separately.

**Setting up assets:**

If tests reference screenshots or files, create the assets directory and add files with matching paths:
```bash
mkdir -p spec/rainforest/assets/screenshots
mkdir -p spec/rainforest/assets/downloads
```

Update file references in RFML to use relative paths from the test file location.

### 12.5 Converting Visual Editor Patterns to RFML

When reviewing exported tests, you may need to refine the instructions for clarity.

**Click actions:**
```
Visual Editor: Click element with selector ".submit-btn"
RFML: Click the "Submit" button at the bottom of the form.
      Was the form submitted?
```

**Type/fill actions:**
```
Visual Editor: Type "test@example.com" into email field
RFML: Enter "{{logins.email}}" in the email field.
      Is the email entered?
```

**Verification/assertion:**
```
Visual Editor: Assert element contains "Welcome"
RFML: Does the page display "Welcome" after login?
```

**Screenshot references:**
```
Visual Editor: (screenshot embedded in step)
RFML: Compare the dashboard to {{ file.screenshot(./assets/screenshots/dashboard.png) }}.
      Does the dashboard match the expected layout?
```

**Conditional blocks (not supported in RFML):**

Create separate test variants or use flexible instructions:
```
# Instead of conditional "if popup exists, close it"
Close the cookie consent popup if it appears.
Is the popup closed or not present?
```

### 12.6 Handling Unsupported Features

**Tests with `has_wisp: true`:**

These tests use features that cannot be represented in RFML and will cause download to fail. Keep these tests in the Visual Editor.

**Conditional blocks:**

Options:
1. Keep the test in Visual Editor (recommended for complex conditionals)
2. Create multiple test variants for each condition path
3. Use flexible step wording ("Close the popup if present")
4. Create snippet alternatives (`login_with_popup`, `login_no_popup`)

**AI-powered element matching:**

Replace with specific element descriptions:
```
# Instead of AI-matched "submit button"
Click the blue "Submit Order" button below the order summary.
```

**DOM-based selectors:**

RFML uses human-readable instructions, not selectors:
```
# Instead of selector-based matching
Click the third item in the navigation menu labeled "Settings".
```

**Complex automation actions:**

Drag-and-drop and complex mouse interactions require text instructions:
```
Drag the "High Priority" item from the backlog column to the "In Progress" column.
Is the item now in the "In Progress" column?
```

### 12.7 Incremental Migration Strategy

**Phase 1: Export and validate (read-only)**

1. Download all tests:
   ```bash
   rainforest download --test-folder ./spec/rainforest-export/
   ```
2. Review exported files without uploading
3. Identify tests that exported cleanly vs. those needing Visual Editor
4. Document tests with unsupported features

**Phase 2: Establish CI/CD pipeline**

1. Set up version control for exported tests
2. Configure CI to validate RFML syntax:
   ```bash
   rainforest validate
   ```
3. Add upload step to deployment pipeline:
   ```bash
   rainforest upload
   ```

**Phase 3: Make RFML the source of truth**

1. Reorganize files into recommended structure
2. Move tests from export folder to organized structure
3. Upload reorganized tests:
   ```bash
   rainforest upload
   ```
4. Run tests to verify they work:
   ```bash
   rainforest run --tag smoke
   ```
5. Begin making edits in RFML files instead of Visual Editor

**Phase 4: Maintain hybrid approach**

1. Keep Visual Editor for:
   - Tests with conditional blocks
   - Tests requiring AI element matching
   - Quick prototyping and debugging
2. Use RFML for:
   - Stable, well-defined tests
   - Tests requiring code review
   - Tests managed in CI/CD

### 12.8 Maintaining Sync Between Editors

**Bi-directional workflow:**

Changes in RFML:
```bash
# Edit locally, then upload
rainforest upload
```

Changes in Visual Editor:
```bash
# Pull updates from teammates
rainforest download --tag affected-tests
```

**Avoiding conflicts:**

Designate a source of truth for each test:
- Tests managed via RFML: Edit locally, upload changes
- Tests managed via Visual Editor: Download periodically, don't edit locally

**Using branches for experiments:**

Test RFML changes without affecting production:
```bash
# Create a branch
rainforest branch new experiment-checkout-update

# Upload changes to branch
rainforest upload --branch experiment-checkout-update

# Test on branch
rainforest run --tag checkout --branch experiment-checkout-update

# Merge if successful
rainforest branch merge experiment-checkout-update
```

**Overwrite behavior:**

`rainforest download` overwrites local files without prompting. The CLI does not delete local files that no longer exist on the server. Track deletions via Git.

---

## Quick Reference

### Required Fields
```
#! unique_id
# title: Test Title
# start_uri: /path
# type: test
```

### Optional Fields
```
# site_id: 123
# platforms: 1001, 1002
# tags: smoke, login
# feature_id: 456
# state: enabled
# priority: P1
# execute: true
```

### Step Format
```
Action instruction for the tester.
Verification question ending with?
```

### Embedding Snippets
```
- snippet_id

# redirect: false
- snippet_id
```

### File References
```
{{ file.screenshot(./path/to/image.png) }}
{{ file.download(./path/to/file.csv) }}
```

### Test Data
```
{{group.field}}                    # Static or dynamic data
{{random.email}}                   # Built-in random
{{date_time.now}}                  # Date/time
{{sms.number}}                     # SMS testing
{{rainforest.environment_id}}      # Environment info
{{data.field_{{rainforest.environment_id}}}}  # Conditional data
```

---

## Related Documentation

- [RFML Syntax Reference](rfml-reference.md) - Complete syntax specification
- [CLI Reference](../cli-reference.md) - All CLI commands and options
- [Built-In Data](configuration/built-in-data.md) - Complete variable list
- [Dynamic Data](configuration/dynamic-data.md) - CSV upload details
- [SMS Test Data](configuration/sms-test-data.md) - SMS testing setup
- [Conditional Data](configuration/conditional-environmental-test-data.md) - Environment-specific data
