# How to Run Tests Using the Tester Community

Learn how to run Tester Community tests using features, run groups, and saved filters.

Rainforest regression testing allows you to write scripted test cases and execute them continuously and on-demand by our [Tester Community](testing-with-the-tester-community)  or virtual machines using our [Automation Service](testing-with-the-automation-service) .

This article walks you through how to run your tests using our *<Glossary>Tester Community</Glossary>*.

## Running Single or Multiple Tests from the Tests Page

1. Click the Tests icon (paper) in the navigation bar, then select Tests.
2. On the **Tests** page, select filters in the left sidebar to narrow down the test list. (Optional)
3. Click the checkboxes for the tests you want to run.
4. Click the Bulk Actions menu and select Run.

<Image align="center" alt={320} border={false} caption="Selecting tests to run." title="Screen Shot 2022-02-04 at 3.05.48 PM.png" src="https://files.readme.io/4fdc1be-Screen_Shot_2022-02-04_at_3.05.48_PM.png" width="smart" />

5. Change the option under *How this run will be executed* to run the Tester Community tests. (Optional)

<Image align="center" alt={1252} border={true} caption="Selecting the run method." title="Screen Shot 2021-04-19 at 1.08.24 PM.png" src="https://files.readme.io/04d6cae-Screen_Shot_2021-04-19_at_1.08.24_PM.png" width="80%" />

## Running a Feature

There are three ways to trigger a run of a feature:

1. On the **Features** page, click the Run Feature button and select the settings to use. Change the *How this run will be executed* section to select Tester Community if not already selected.
2. With the  <Anchor label="CLI" target="_blank" href="how-to-install-the-cli">CLI</Anchor> , run the feature with the following command:

```
run --feature [Feature_ID]
```

1. Add the feature to a run group by clicking the Add to Run Group button.

<Image align="center" alt={984} border={false} caption="Running a feature." title="Screen Shot 2022-02-04 at 3.08.18 PM.png" src="https://files.readme.io/1b1075f-Screen_Shot_2022-02-04_at_3.08.18_PM.png" width="80%" />

## Executing a Run Group

There are three ways to execute a run group:

1. On the **Run Groups** page, click the Run button.
   To always use the Tester Community, select the run method in the Run Group settings. To change the option for this run only, use the Run modal.
2. In the <Anchor label="CLI" target="_blank" href="how-to-install-the-cli">CLI</Anchor> , execute the run with the following command:

```
run --run-group [ID]
```

1. Click the Schedule icon (wrench) to automatically execute the run group on the days and times you choose.

<Image align="center" alt={1144} border={false} caption="Executing a run group." title="2022-02-04_14-42-16 (1).gif" src="https://files.readme.io/078bfa1-2022-02-04_14-42-16_1.gif" width="80%" />

## Running a Saved Filter

There are three ways to run a saved filter:

1. Use the Filters panel.
   <ol style={{ listStyleType: "lower-alpha" }}>
     <li>Open the saved filter from the Filters panel.</li>
     <li>Select your tests.</li>
     <li>Click the Run icon.</li>
     <li>Select the run platforms.</li>
   </ol>
2. In the <Anchor label="CLI" target="_blank" href="how-to-install-the-cli">CLI</Anchor> , execute the run with the <code>run --filter \[ID]</code> command.
3. Select the tests from the saved filter view to add and trigger the run group.

<Image align="center" alt={1152} border={false} caption="Running your tests from a saved filter." title="2022-02-04_15-33-39 (1).gif" src="https://files.readme.io/2ba350b-2022-02-04_15-33-39_1.gif" width="80%" />

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*