# FAQ

Frequently asked questions about executing tests.

## How many tests can I run in parallel?

As many as your testing environment can handle. There’s no limit to the number of tests you can run in parallel.

## How can I limit the number of concurrent virtual machines accessing my environment?

Suppose your testing environment has issues with the number of automation agents accessing it. In that case, you can set a concurrency limit on the <a href="https://app.rainforestqa.com/settings/global" target="_blank">Global Settings</a> page. For more information, see <Anchor label="Managing the Concurrency Limit" target="_blank" href="managing-the-concurrency-limit">Managing the Concurrency Limit</Anchor> .

## Can I run tests on different browsers or devices within the same run group?

While we recommend grouping tests by platform to manage run settings more easily, you can run individual tests on different platforms. To do so, update your test-level run settings. For more information, see <Anchor label="Managing Test-Level Run Settings" target="_blank" href="managing-test-level-run-settings">Managing Test-Level Run Settings</Anchor> .

## How can I set default browsers or devices?

Select your default platforms on the <a href="https://app.rainforestqa.com/settings/platforms" target="_blank">Platforms</a> settings page. These are preselected when starting runs but can be overridden by <Anchor label="run group settings" target="_blank" href="how-to-create-and-manage-a-run-group">run group settings</Anchor>  or <Anchor label="test-level run settings" target="_blank" href="managing-test-level-run-settings">test-level run settings</Anchor> .

## Can I change the run group settings via the CLI?

Run groups are set to run on the configurations defined in the [run group settings](how-to-create-and-manage-a-run-group#editing-a-run-group)  (environment, browsers, crowd, location) unless different parameters are passed. Set the parameters <code>--environment-id</code>, <code>--browsers</code>, or <code>--crowd</code> to use different settings for the run. For more information, see our <a href="https://github.com/rainforestapp/rainforest-cli" target="_blank">CLI documentation</a>.

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*