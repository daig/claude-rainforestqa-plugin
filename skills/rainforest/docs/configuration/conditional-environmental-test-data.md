# Conditional/Environmental Test Data

Learn how environment-specific test data can make your tests more dynamic.

In Rainforest, you can tailor test data to the environment. Embed <code>{`{{rainforest.environment_id}}`}</code> in an existing <Glossary>dynamic data</Glossary> placeholder to specify the data to use for each environment. When the test runs, the placeholder is replaced with the environment ID.

This feature is useful when you require dynamic data that changes based on where your test runs. Without this feature, you'd have to replicate the test for each environment.

## How It Works

This is best illustrated by providing a demonstration.

### 1. Find the environment ID.

Navigate to <a href="https://app.rainforestqa.com/settings/sites" target="_blank">Settings > Sites</a> and click on an environment to reveal its ID.

<Image align="center" alt="Locating your environment ID in Settings" border={false} caption="Locating your environment ID." title="Screen Shot 2022-09-02 at 9.26.32 AM.png" src="https://files.readme.io/d417ef1-Screen_Shot_2022-09-02_at_9.26.32_AM.png" />

### 2. Specify the environment IDs in each column header.

In your dynamic data CSV, include the environment ID in the header for each column you want to associate with an environment. You can place the ID anywhere in the column title, as long as it's consistent throughout.

In the following example, column B is associated with environment 557.

<Image align="center" alt="A dynamic data CSV file with environment IDs" border={false} caption="A dynamic data CSV file." title="Screen_Shot_2017-03-09_at_7.41.59_PM.png" src="https://files.readme.io/f44e0d3-Screen_Shot_2017-03-09_at_7.41.59_PM.png" />

### 3. Upload your dynamic data CSV file.

Once the file has been uploaded, a preview appears, showing you the placeholders for each environment.

<Image align="center" alt="A preview showing placeholders and environment IDs" border={false} caption="A preview showing placeholders and environment IDs." title="Screen_Shot_2017-03-06_at_10.04.39_AM.png" src="https://files.readme.io/ddc0cb2-Screen_Shot_2017-03-06_at_10.04.39_AM.png" />

### 4. Add your conditional data to a test step.

* When you write your test, use <code>{`{{rainforest.environment_id}}`}</code> to specify the environment ID for the run.
* In the example below, the column <code>{`var_{{rainforest.environment_id}}`}</code> is called inside the `{{test_conditional_vars}}` placeholder file by writing:

  `{{test_conditional_vars.var_{{rainforest.environment_id}}}}`

<Image align="center" alt="Specifying the environment ID in a test step" border={false} caption="Specifying the environment ID." title="Screen_Shot_2017-09-26_at_3.28.13_PM.png" src="https://files.readme.io/5934480dd10de0f5c098a9312d8e42866ba5feb02dcd9472aa249cf1e0007ae9-Screenshot_2025-08-25_at_11.04.33_AM.png" />

Rainforest uses the column tied to the environment specified in the column header when running your test. In this example, environment "5098" was used and returned a value of "4c."

<Image align="center" border={true} src="https://files.readme.io/8e1a640a012dd13f0ccc93f394382a943e1b7f5b9e6fec10fe5122bb1db3dbde-Screenshot_2025-08-25_at_11.06.50_AM.png" className="border" />

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*