# How to Send Test Failures to Jira

Learn how to create Jira tickets from Visual Editor test failures.

## Overview

Rainforest supports creating Jira tickets from failed run results. You can create tickets rich in information about the test failure, including tester logs, comments screenshots, and the test result in Rainforest. Put the results into sprints to address the failures as part of your existing software development process.

There are two options for Jira integration: [automatic reporting](#enabling-automatic-error-reporting-for-jira) and [manual reporting](#enabling-jira-manual-error-reporting).

## Enabling Automatic Error Reporting for Jira

By default, setting up Jira integration enables automatic error reporting.

1. Complete the steps to set up Jira integration in Rainforest. For more information, see the  [Jira](jira-integration)  integration article.
2. Navigate to the <a href="https://app.rainforestqa.com/settings/integrations" target="_blank">Integrations</a> settings page in Rainforest.
3. Find a previously configured Jira integration under *Test Failure*.
4. Ensure the “Enable manual error reporting” checkbox is **unchecked**.
5. Click Save.

> 👍 Jira Ticket Information
>
> When a test fails, Rainforest automatically creates a separate Jira ticket for each failed platform. The title appears in the format <code>\[your project key]-number</code>. As an example, for the Rainforest project *RFT*, the title might be *RFT-1*.

### Troubleshooting

If tickets are not being automatically created, please ensure that there are no open or in progress tickets for the test you are working on. New tickets will not be created until the previous ticket is resolved or removed.

Please reach out to the team at [support@rainforestqa.com](mailto:support@rainforestqa.com) for additional troubleshooting support.

## Enabling Jira Manual Error Reporting

Perform the following steps to override [automatic error reporting](#enabling-automatic-error-reporting-for-jira).

1. If you haven’t do so already, complete the <Anchor label="steps" target="_blank" href="jira-integration#setting-up-a-rainforest-application-link-in-jira">steps</Anchor>  to set up Jira integration in Rainforest.
2. Navigate to the <a href="https://app.rainforestqa.com/settings/integrations" target="_blank">Integrations</a> settings page in Rainforest.
3. Find a previously configured Jira integration under *Test Failure*.
4. Under *Additional Settings*, click the “Enable manual error reporting” checkbox.
5. Click Save.

<Image align="center" alt={1010} border={true} caption="JIRA Integration with Manual Error Reporting enabled." title="jiraexport1.png" src="https://files.readme.io/7a2daf6-jiraexport1.png" width="80%" />

## Sending Test Failures to Jira Manually

Now that manual error reporting is enabled, select which failed results you want to use to create a Jira ticket.

1. Navigate to a failed test result by clicking the red X at the top of a test page.
2. Click the 3-dot icon above the test result video and select Create ticket in JIRA.
3. Select the Jira board to use for the export.
4. Select the platforms you want to include.
5. Click the Export button.

## What’s Included in the Jira Ticket

In the Jira ticket description, you’ll find:

* The failed test steps
* A screenshot from the failed step
* A link to the HTTP logs from each tester

<Image align="center" alt={878} border={true} caption="Test failure information." title="3.png" src="https://files.readme.io/968389d-3.png" width="80%" />

## Jira Error Codes During Manual Export

**Code 400.** A generic error code, which could be due to a variety of factors:

* The Jira instance is missing required fields.
* The Jira ticket contains invalid field values.
* The Jira project contains fields that cannot be set for the issue type.
* The Jira ticket is being created by a user who does not have the necessary permissions.
* The Jira cannot create a sub-type in a project different from that of the parent issue.
* The Jira is trying to create a sub-task when the option to create sub-tasks is disabled.

**Code 401.** An authentication error.

**Code 5nn**. An unexpected server error. Try again later or contact support to diagnose.

For more information on Jira’s error codes, see Atlassian’s <a href="https://developer.atlassian.com/cloud/jira/platform/rest/v2/intro/" target="_blank">Jira REST API</a> documentation.

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*