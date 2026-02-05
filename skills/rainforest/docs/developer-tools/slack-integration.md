# Slack

Learn how to use Slack to receive Rainforest run result notifications.

## Overview

Rainforest supports using Slack to notify your team of run results as they happen. Visit the <a href="https://app.rainforestqa.com/settings/integrations" target="_blank">Integrations</a> settings page to set up Slack notifications for run completions, run errors, webhook timeouts, and test failures. If you prefer getting only specific notifications, you can filter them using tags and folders.

## Setting Up Notifications

1. Make sure you are logged in to Rainforest and your Slack account in the web browser.
2. Click the Settings icon (gear) in the navigation bar, then select Integrations.
3. On the **Integrations** page, select “Slack” from the dropdown menu next to any notification event.

<Image align="center" alt={1586} border={true} caption="Selecting Slack from the dropdown." title="Screen Shot 2021-06-16 at 5.21.05 PM.png" src="https://files.readme.io/eb8d5ac-Screen_Shot_2021-06-16_at_5.21.05_PM.png" width="80%" />

4. The first time you configure Slack integration, you need to give Rainforest permission to access Slack.

<Image align="center" alt={1180} border={true} caption="Setting up Slack permissions." title="2.png" src="https://files.readme.io/495f94a-2.png" width="80%" />

5. After allowing the connection, you return to the **Integrations** page, where you can configure notifications for any Slack channel.
6. Repeat the process for every notification you want to receive.

<Image align="center" alt={900} border={true} caption="A successful test run notification." title="1.png" src="https://files.readme.io/1a92af3-1.png" width="80%" />

## Rainforest Notification Types

* **Run Completion.** Includes a summary of the run name, when it was started, result, duration, environment, release, and a link to all passing tests.
* **Run Error.** Informs you when any run has an error and includes a helpful message explaining the error.
* **Test Failure.** Notifies you of individual test failures and includes a link to the test and tester comments. The comments appear in Slack with a link to the failing test. This notification type is useful when you have a mature, stable test suite. However, we don’t recommend using it if you expect many individual test failures.
* **Rainforest QA System Status.** To receive system <a href="https://status.rainforestqa.com/#" target="_blank">status notifications</a> in a slack channel, add our RSS feed:
  > /feed subscribe <a href="https://status.rainforestqa.com/history.rss" target="_blank">[https://status.rainforestqa.com/history.rss](https://status.rainforestqa.com/history.rss)</a>
  * For more information, see <a href="https://slack.com/help/articles/218688467-Add-RSS-feeds-to-Slack" target="_blank">Add RSS Feeds to Slack</a>.

## Disconnecting Your Slack Workspace from Rainforest

If you want to reset or remove your Slack workspace, contact the Rainforest Support team for assistance.

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*