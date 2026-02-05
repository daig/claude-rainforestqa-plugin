# Kicking Off Runs from Zapier

Learn how to kick off Rainforest QA runs in Zapier

# Overview

Kicking off test runs using Zapier is another no-code way to integrate Rainforest QA into your release process. By using Webhooks by Zapier you can define a trigger event that will automatically kick off a Rainforest QA run group.

# Setup

In Zapier, you’ll set this up as a two-step action using Webhooks by Zapier.

The first step is defining the action that will trigger the Rainforest run. The second step is triggering the Rainforest run using the Rainforest API and corresponding run group command.

Below is an example of how we at Rainforest QA use Zapier to kick off runs when we make changes to our marketing site in Webflow.

# Example using Webflow and Zapier

## Step 1

```
1. Webhooks by Zapier
   Trigger Event: Catch Hook
   [copy URL generated here by Zapier and add as `Site publish` Webhook URL in Webflow
```

<Image border={false} src="https://files.readme.io/dd1c4d2-Screenshot_2023-05-25_at_10.42.47_AM.png" />

## Step 2

```
2. Webhooks by Zapier
   Action Event: POST
   URL:https://app.rainforestqa.com/api/1/run_groups/<run group ID>/runs
   Payload Type: json
   Wrap request in Array: No
   Unflatten: Yes
   Headers:
     Client-Token    <API key copied from RF Settings->Integrations page>
```

<Image border={false} src="https://files.readme.io/a362ebb-Screenshot_2023-05-25_at_10.45.50_AM.png" />

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*