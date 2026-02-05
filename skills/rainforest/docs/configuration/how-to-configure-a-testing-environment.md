# How to Configure a Testing Environment

Learn how to support testing at every stage of your deployment pipeline.

Use the <a href="https://app.rainforestqa.com/settings/sites" target="_blank">Sites and Environments</a> page to configure your testing environments. A testing environment is a dedicated space to support the creation, execution, and maintenance of test cases. A stable environment should be configured based on the requirements of the <a href="https://en.wikipedia.org/wiki/System_under_test" target="_blank">System under test</a> (SUT).

An *environment* is a stage along a deployment pipeline. Often, environments are named *Dev*, *QA*, *Staging*, and *Production*. When you run a group of tests, they execute using one environment. Each environment can optionally have a <a href="/docs/using-webhooks" target="_blank">webhook</a>.

## Adding an Environment

1. On the **Sites and Environments** page, click the New Environment link.
2. Key in the environment name.
3. Key in the webhook URL. (Optional)
4. Click the Create button.

<Image alt={994} border={false} caption="Adding a new environment." title="Screen Shot 2021-05-21 at 5.26.33 PM.png" src="https://files.readme.io/018f16d-Screen_Shot_2021-05-21_at_5.26.33_PM.png" />

When you add an environment, it’s available to every site.

## Deleting an Environment

1. On the **Sites and Environments** page, select the environment.
2. Click the Trash Can icon in the pop-up.

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*