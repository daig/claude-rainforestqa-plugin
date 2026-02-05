# Test Retries

Learn how the Automation Service helps you address test flakiness.

## Overview

*Flakiness* is a term used to describe sporadically failing tests. These tests don’t produce the same result each time they run, despite making no changes to the test or underlying code. Common causes include:

* Network issues
* Concurrency or load issues
* Test environment sluggishness
* Test order dependency
* Nondeterministic behaviors in the application
* Issues with the test itself
* Intermittent bugs

Though some level of flakiness occurs in any test automation, unreliable results can hinder team productivity and undermine confidence in testing accuracy. For this reason, it’s essential to develop a strategy to mitigate flakiness and isolate and handle flaky tests.

Rainforest can retry failed tests executed by our Automation Service to help reduce flaky results and unwanted continuous integration build failures. In doing so, your team saves valuable time and resources.

## How It Works

When you configure Test Retries, Rainforest automatically retries your failed test up to *n* times until a passed result is produced. For example, after specifying 2 retry attempts, Rainforest retries a failed test up to 2 additional times (for a total of 3 attempts) until a passed result is produced or until all attempts fail. All tests that didn’t pass are rerun. This includes failed tests, tests with no results, and errored tests.

Assuming we have configured Test Retries with 2 retry attempts, here is how a test might run:

1. A test runs for the first time. If the test passes, the result is a Pass, and no retry attempts occur.
2. If the test fails, Rainforest immediately attempts to run the test a second time.
3. If the test passes on the second attempt, the result is a Pass, and no further retries occur.
4. If the test fails on the second attempt, Rainforest attempts to run the test a third and final time.
5. If the test passes on the third attempt, the result is a Pass.
6. If the test fails on the third attempt, the result is a Fail.

<Image alt={1107} border={false} caption="How Test Retries works." title="retries_flow1.png" src="https://files.readme.io/fcf2fc6-retries_flow1.png" />

The goal is to reduce unwanted noise in your test results while providing useful information to help you investigate and address sources of flakiness. For this reason, we flag flaky test results and provide debugging tools.

Runs containing at least one inconsistent test result (a failure passed when retried) are flagged with an exclamation icon.

<Image align="center" alt={1840} border={false} caption="The Run Results page." title="Screen Shot 2022-01-12 at 9.26.28 AM.png" src="https://files.readme.io/f77c5a8-Screen_Shot_2022-01-12_at_9.26.28_AM.png" width="80%" />

On the **Run Summary** page, tests that produced a flaky result are flagged with an exclamation icon, and the number of retry attempts is noted.

<Image align="center" alt={1194} border={false} caption="The Run Summary page." title="Eucalyptus Tree.png" src="https://files.readme.io/85805ca-Eucalyptus_Tree.png" width="80%" />

The **Test Results** page displays the result of each retry attempt, along with the reproduction video. With this information, you can investigate and debug any failed retry attempt, even when the ultimate result is a passed test.

<Image align="center" alt={1870} border={false} caption="The Test Results page." title="Screen Shot 2022-01-12 at 9.21.54 AM.png" src="https://files.readme.io/02633cf-Screen_Shot_2022-01-12_at_9.21.54_AM.png" width="80%" />

## Configuring Test Retries

Test Retries is configured as a global setting, though you have the option to override this setting for any test run.

### Global Configuration

You configure a maximum number of retries on the <a href="https://app.rainforestqa.com/settings/global" target="_blank">Global Settings</a> page. With a setting > 0, any Automation Service test that fails is retried up to the maximum number of times or until a passed result is produced.

If your account was created after January 12, 2022, your global setting is automatically configured for 1 maximum retry attempt, though you can modify it.

**Note:** The maximum number you can configure is 3, for a total of 4 attempts.

<Image align="center" alt={468} border={false} caption="The Global Settings page." title="Global Settings.png" src="https://files.readme.io/f801455-Global_Settings.png" width="smart" />

### Custom Configurations

You can override the global setting when you run tests or create a run group. Doing so is useful for situations where you might want to apply a different number of retries or disable retries altogether.

When running tests or creating run groups, “Use Test Retries global setting” defaults to <code>on</code>. This means that your run inherits the test value configured in Global Settings, which could be 0, 1, 2, or 3. You have the option to toggle this setting to <code>off</code> and apply your own value.

<Image align="center" alt={2878} border={false} caption="The New Run modal." title="Screen Shot 2022-01-12 at 8.48.22 AM.png" src="https://files.readme.io/53b783f-Screen_Shot_2022-01-12_at_8.48.22_AM.png" width="80%" />

### Running Tests from the CLI

You can use the <code>--automation-max-retries</code> flag in the CLI to override the setting for a specific run. If you omit the flag, the default from your account or run group is used.

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*