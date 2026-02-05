# Quick Start Guide

Learn how to run Rainforest tests and integrate them into your QA workflow.

<HTMLBlock>
  {`
  <style>
  .responsive-embed-container {
  	position:relative;
  	overflow:hidden;
  	padding-bottom:56.25%;
  	height:0;
  	max-width: 100% !important;
  }
  .responsive-embed-container iframe, .responsive-embed-container object, .responsive-embed-container embed {
  	position:absolute;
  	left:0;
  	top:0;
  	height:100%;
  	width:100%;
  }
  </style>
  `}
</HTMLBlock>

Welcome to Rainforest. In this article, we show you how to:

* Add your site to Rainforest
* Write your first test
* Set up a testing schedule
* Integrate results notifications and bug reporting into your QA workflow

<HTMLBlock>
  {`
  <div class="responsive-embed-container">
    <iframe width="560" height="315" src="https://www.youtube.com/embed/2Qd3kJg_DTE" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
  </div>
  `}
</HTMLBlock>

## Adding Your Site URL or Mobile App to Rainforest

1. Click the Settings icon (gear) in the navigation bar.
2. On the **Settings** page, select <a href="https://app.rainforestqa.com/settings/sites" target="_blank">Sites</a>.
3. Click “+ New Web Site.”
4. Key in the *Site Name*, such as “Google.”
5. Key in the site URL, such as `https://google.com/`.
6. Click the Create button.

### Multiple Environments

If you plan to include other environments such as Staging and Production, click the dropdown next to the site and add the URLs, such as `https://staging.google.com/` and `https://dev.google.com/`. For more information, see <a href="/docs/setting-up-sites-and-environments" target="_blank">Setting Up Sites and Environments</a>.

**Note:** Site security is essential. To ensure testers can reach your site, see <a href="/docs/accessing-test-environments" target="_blank">Accessing Test Environments</a> for tips on setting up your testing environment.

<HTMLBlock>
  {`
  <div class="responsive-embed-container">
    <iframe width="560" height="315" src="https://www.youtube.com/embed/yooTT4Z52V4" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
  </div>
  `}
</HTMLBlock>

For information on how to test a native mobile application, see <a href="/docs/configuring-mobile-apps-for-testing" target="_blank">Configuring Mobile Apps for Testing</a>. If you don't have access to this feature and would like it, contact the Rainforest Support team.

## Writing and Running Your First Test

Rainforest makes it possible to create functional, UI-level tests in a matter of minutes. You can run them on demand and in parallel using our Automation Service or Tester Community. And no code is required.

There are two test types: <Glossary>Visual Editor</Glossary> and <Glossary>Plain-Text Editor</Glossary>. You don’t need to pick just one. Many customers use a combination to maximize their testing capabilities. Let’s start by writing a Visual Editor test.

<HTMLBlock>
  {`
  <div class="responsive-embed-container">
    <iframe width="560" height="315" src="https://www.youtube.com/embed/UG7y_z0xY34" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
  </div>
  `}
</HTMLBlock>

### Visual Editor Tests

You write Visual Editor tests in a structured, no-code language. The test steps are defined in terms of actions (*Click*, *Type*, and *Hover*) and targets (screenshots of UI elements such as buttons and fields).

When writing your test steps, use actions and targets. Then, use *Preview Action* to replay the actions on the virtual machine to ensure they work before publishing and running the test.

Unlike Plain-Text Editor tests, you can run Visual Editor tests using our Automation Service for faster execution. If you require human feedback, run the tests using our <a href="/docs/testing-with-the-tester-community" target="_blank">Tester Community</a>, a global crowd of thousands of human testers.

<HTMLBlock>
  {`
  <div class="responsive-embed-container">
    <iframe width="560" height="315" src="https://www.youtube.com/embed/nmchFJLuSfo" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
  </div>
  `}
</HTMLBlock>

Selecting our Automation Service allows you to run fast, automated web browser execution of your tests. Or you can choose to use our Tester Community.

<Image align="center" alt={1429} border={false} caption="Selecting the run method." title="Screen Recording 2021-01-25 at 04.42 PM.gif" src="https://files.readme.io/8c8e511-Screen_Recording_2021-01-25_at_04.42_PM.gif" />

### Plain-Text Editor Tests

You write Plain-Text Editor tests using an action/question format. Tests are executed in parallel by two or more testers from our <a href="/docs/testing-with-the-tester-community" target="_blank">Tester Community</a>. Following are the high-level steps covered in the next video.

1. Write an example sign-up test for Amazon.
   Insert <Glossary>test data</Glossary>, screenshots and downloadable files, and embed tests for easy test-writing and maintenance.
2. Preview your test and verify that it works before publishing it.
3. Run the test on the browser and environment of your choice.

<HTMLBlock>
  {`
  <div class="responsive-embed-container">
    <iframe width="560" height="315" src="https://www.youtube.com/embed/GAH-9Gdsd8Q" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
  </div>
  `}
</HTMLBlock>

## Checking Your Automation Service Test Results

Navigate to the <a href="https://app.rainforestqa.com/runs" target="_blank">Results</a> page to view the test results. If your test passed, you’re all set. If not, determine where the failure occurred, make the correction, and run again.

## Investigating Failed Tests Run by the Tester Community

<HTMLBlock>
  {`
  <div class="responsive-embed-container">
    <iframe width="560" height="315" src="https://www.youtube.com/embed/_JN4WnTYHO4" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
  </div>
  `}
</HTMLBlock>

* **Determine the cause of the failure.** View the reproduction video. For more information, see <a href="/docs/working-with-automation-service-results" target="_blank">Working with Automation Service Results</a>.
* **Categorize your failure.** <a href="/docs/how-to-categorize-failures" target="_blank">Failure categorization</a> allows you to add failure notes and send the failure to team members so they can take action. Failure categories also display in the Dashboard in the form of a to-do list. You can track your failure reasons over time using <a href="/docs/rainforest-analytics-overview" target="_blank">Rainforest Analytics and Reporting</a>.

<Image align="center" alt={1522} border={false} caption="Categorizing a failure." title="Screen Recording 2021-01-25 at 04.50 PM.gif" src="https://files.readme.io/7bd5d10-Screen_Recording_2021-01-25_at_04.50_PM.gif" />

## Setting Up Testing Schedules and Organizing Test Suites

Let’s set up a testing schedule. In this section, we create a run group called “Smoke Tests” and set an automatic testing schedule. Tests or test groups can also be kicked off programmatically using our <a href="https://github.com/rainforestapp/rainforest-cli" target="_blank">CLI</a>. Moreover, you can integrate with <Anchor label="CircleCI" target="_blank" href="circleci-integration">CircleCI</Anchor>.

1. Click the **Tests** page icon (paper) in the navigation bar.
2. Select *Run Groups* from the sub-menu.
3. Create a Run Group.
4. Set up a testing schedule. (Optional)
5. Return to the **Tests** page.

When you’re ready, select any number of tests by clicking the checkboxes, then clicking the Add to Run Group icon (clock).

We have many other features to help you organize your test suite, including Tags, Features, and Saved Filters. To learn more about test suite organization, check out <a href="https://youtu.be/WQl-lmiegE0" target="_blank">this video</a> or see <a href="/docs/organizing-tests-by-run-group" target="_blank">Organizing Tests by Run Group</a>.

## Integrating Rainforest into the Workflow

* **Results Notifications**
  Send notifications via email or use our <a href="/docs/slack-integration" target="_blank">Slack Integration</a> to feed results into a Slack channel. This is a great way to keep your team engaged. If you don’t use Slack, set up email results notifications on the <a href="https://app.rainforestqa.com/settings/integrations" target="_blank">Integrations</a> page. You can also integrate with <a href="/docs/microsoft-teams-notifications" target="_blank">Microsoft Teams</a>.
* **Issue Reporting**
  Set up <a href="/docs/jira-integration" target="_blank">Jira Integration</a> to create tickets from test failures with a single click.

## 6. Optimizing and Expanding

So far, we’ve done the following:

* Designed and built our initial test suite
* Set a test execution cadence
* Developed workflows for results triaging and failure recovery

But there’s still more we can do.

* **Get Additional Tests into Rainforest**
  Continue writing tests yourself. Alternatively, you can submit text or video outlines to our <a href="/docs/using-the-test-writing-service" target="_blank">Test Writing Service</a> and let our trained test authors take on the heavy lifting.
* **Consider Exploratory Testing**
  Introduce regular exploratory test runs to bug-bash new features and test the edges of your application. And you don’t have to do any test writing. For more information, see <a href="/docs/using-exploratory-testing" target="_blank">Using Exploratory Testing</a>.
* **Try Testing a Mobile App**
  Let us know if you’d like access to <a href="/docs/configuring-mobile-apps-for-testing" target="_blank">mobile app testing</a>. And check out <a href="/docs/supported-platforms" target="_blank">Supported Web Browsers and Mobile Device Specs</a> and <a href="https://go.rainforestqa.com/rs/601-CFF-493/images/RainforestQA-Scaling-Mobile-QA-guide.pdf" target="_blank">Scaling Mobile QA Guide</a>.

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*