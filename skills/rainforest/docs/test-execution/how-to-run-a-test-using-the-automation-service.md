# How to Run Tests Using the Automation Service

Learn how to execute a test or a group of tests using our automated testing platform.

Rainforest regression testing allows you to write scripted test cases and execute them continuously and on demand by our <Glossary>Tester Community</Glossary> or <Glossary>Automation Service</Glossary>.

This article walks you through how to run your tests using the Automation Service.

## Running Single or Multiple Tests from the Tests Page

1. Click the Tests icon (paper) in the navigation bar, then select Tests.
2. On the **Tests** page, use filters in the left sidebar to narrow down the test list. (Optional)
3. Click the checkboxes for the tests you want to run.
4. Click the Bulk Actions menu and select Run.

<Image align="center" alt={320} border={true} caption="Selecting the tests to run." title="Screen Shot 2022-02-04 at 3.05.48 PM.png" src="https://files.readme.io/9332498-Screen_Shot_2022-02-04_at_3.05.48_PM.png" width="smart" />

5. Confirm that the option under *How this run will be executed* is set to run with the Automation Service.

<Image alt={564} border={true} caption="Selecting the run method." title="Screen Shot 2022-02-04 at 3.07.17 PM.png" src="https://files.readme.io/536298a-Screen_Shot_2022-02-04_at_3.07.17_PM.png" />

> 👍 Pro Tip
>
> Tests created using the Visual Editor and executed by the Automation Service are optimized for the browser they were created on. Though you can execute a test with multiple browsers, we suggest running it on the browser used to create it for the best results.
>
> For testing with multiple browsers, we recommend using our Tester Community.

## Running a Feature

There are three ways to trigger the run of a feature:

1. On the **Features** page, click the Run Feature button and select your settings. Change the *How this run will be executed* section to the Automation Service if not already selected.
2. In the <Anchor label="CLI" target="_blank" href="how-to-install-the-cli">CLI</Anchor> , run the feature with the following command:

```
run --feature [Feature_ID] --execution-method automation
```

1. Add the feature to a run group by clicking the Add to Run Group button. See below about running tests in a Run Group.

<Image align="center" alt={984} border={true} caption="Running a feature." title="Screen Shot 2022-02-04 at 3.08.18 PM.png" src="https://files.readme.io/daf73be-Screen_Shot_2022-02-04_at_3.08.18_PM.png" width="80%" />

## Executing a Run Group

There are three ways to execute a run group:

1. On the **Run Groups** page, click the Run button.
   To always use the Tester Community, select the run method in the Run Group settings. To change the option for this run only, use the Run modal.
2. In the <Anchor label="CLI" target="_blank" href="how-to-install-the-cli">CLI</Anchor> , execute the run with the following command:

```
run --run-group [ID] --execution-method automation
```

1. Click the Schedule icon (wrench) to automatically execute the run group on the days and times you choose.

<Image align="center" alt={1144} border={true} caption="Executing a Run Group." title="Screen Shot 2022-02-04 at 3.09.20 PM.png" src="https://files.readme.io/963da15-Screen_Shot_2022-02-04_at_3.09.20_PM.png" width="80%" />

## Running a Saved Filter

There are three ways to run a saved filter:

1. Use the Filters panel.
   <ol style={{listStyleType: 'lower-alpha'}}>
     <li>Open the saved filter from the Filters panel.</li>
     <li>Select your tests.</li>
     <li>Click the Run icon.</li>
     <li>Select the run platforms.</li>
   </ol>
2. In the <Anchor label="CLI" target="_blank" href="how-to-install-the-cli">CLI</Anchor> , execute the run with the following command:

```
run --filter [Filter_ID] --execution-method automation
```

1. Select the tests from the saved filter view to add and trigger the run group.

<Image align="center" alt={1150} border={true} caption="Running your tests from a saved filter." title="2022-02-04_15-11-09 (1).gif" src="https://files.readme.io/b15a358-2022-02-04_15-11-09_1.gif" width="80%" />

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*