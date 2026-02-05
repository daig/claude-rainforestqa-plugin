# CodeShip

Learn how to configure CodeShip to run your Rainforest tests.

Codeship is a hosted continuous integration (CI) server. Using the <a href="https://github.com/rainforestapp/rainforest-cli" target="_blank">Rainforest CLI</a>, it’s easy to configure CodeShip to run your Rainforest test suite after each deployment. We built a <a href="https://github.com/rainforestapp/ci-sample" target="_blank">sample project</a> on Github to show how we integrate with various CI tools, including CodeShip.

## The Flow

Our project is configured to provide a <a href="https://www.rainforestqa.com/blog/2017-05-18-the-role-of-qa-testing-in-continuous-delivery" target="_blank">continuous delivery</a> flow by default. Every time code is pushed to the `develop` branch, CodeShip:

1. Runs the automated tests.
2. Installs the Rainforest CLI.
3. Deploys the `develop` branch to a staging server.
4. Runs the Rainforest tests using the Rainforest CLI on the staging server.

If any step fails, the build fails. This prevents the deployment of broken code to your users.

## Getting Started with CodeShip

For information on how to use CodeShip, we encourage you to check out their <a href="https://documentation.codeship.com/" target="_blank">documentation</a>.

## Configuring Your CodeShip Project

You must use the CodeShip web interface to configure your build. The first step in getting CodeShip to work with Rainforest is to install the <a href="https://github.com/rainforestapp/rainforest-cli" target="_blank">Rainforest CLI</a> in the configuration setup.

Add the following line to the setup section:

```
brew install rainforestapp/public/rainforest-cli
```

<Image alt={1015} border={false} caption="Installing the Rainforest CLI." title="Screen_Shot_2015-06-26_at_12.58.35_PM.png" src="https://files.readme.io/4d34bbb-Screen_Shot_2015-06-26_at_12.58.35_PM.png" />

You must provide CodeShip with your Rainforest API token to trigger the Rainforest run. Configure your Rainforest test data in the project’s settings. You can find your token on the <a href="https://app.rainforestqa.com/settings/integrations" target="_blank">Integrations</a> settings page of your Rainforest account.

Create a `RAINFOREST_TOKEN` environment variable in CodeShip, and you’re done.

<Image alt={1109} border={false} caption="Configuring your Rainforest environment variable in CodeShip." title="Screen_Shot_2015-06-26_at_12.57.57_PM.png" src="https://files.readme.io/143a648-Screen_Shot_2015-06-26_at_12.57.57_PM.png" />

The next step is to configure your deployment process for your staging server. In our example, we’re using Heroku. Refer to the <a href="https://documentation.codeship.com/" target="_blank">CodeShip documentation</a> if you’re using a different hosting provider.

<Image alt={1014} border={false} caption="Configuring your deployment pipeline." title="Screen_Shot_2015-06-26_at_2.16.52_PM.png" src="https://files.readme.io/10b556b-Screen_Shot_2015-06-26_at_2.16.52_PM.png" />

## Testing Your Setup

Test your setup by committing a change to your `develop` branch and pushing it to your Git repository. CodeShip detects the change and deploys your code. This is how many of our customers increase their QA coverage and link Rainforest into their continuous delivery flow.

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*