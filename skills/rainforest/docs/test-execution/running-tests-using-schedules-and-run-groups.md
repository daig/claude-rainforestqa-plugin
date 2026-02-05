# Running and Scheduling Run Groups

Learn how to add flexibility to your test suites while optimizing them.

## Running Tests on a Regular Fixed Schedule

Rainforest has a <Glossary>Run Group</Glossary> feature that makes it easy for your team to run tests whenever it makes sense. To schedule your tests, you can use:

* The <a href="https://app.rainforestqa.com/run_groups" target="_blank">Run Groups</a> page
* Bulk Actions on the <a href="https://app.rainforestqa.com/test" target="_blank">Tests</a> page
* The Visual Editor
* The <a href="https://app.rainforestqa.com/settings/schedules" target="_blank">Scheduled Run Groups</a> page

## Scheduling Tests on the Run Groups Page

1. Navigate to the desired <Anchor label="run group" target="_blank" href="organizing-tests-by-run-group">run group</Anchor> .
2. Click the **Edit** button to configure your run group settings and apply a schedule.
3. Select if you would like the schedule to be daily or a custom schedule.
4. Select the days, run times, and time zone.
5. To add additional run times, click *Add additional time*, and enter the desired run time.
6. Click the *Update* button to save your changes.

<Image align="center" alt="Setting the a run group schedule" border={false} caption="Setting the a run group schedule" src="https://files.readme.io/9dc5729-Screen_Recording_2023-03-21_at_02.00.50_PM.gif" />

## Scheduling Tests using Bulk Actions

1. Navigate to the  <a href="https://app.rainforestqa.com/test" target="_blank">Tests</a> page.
2. Select the checkbox next to the tests you would like to schedule.
3. Click *Schedule by creating a new Run Group*.
4. Name your new run group.
5. Select the days and times you want the tests to run.
6. When you are finished, click the *Create* button.

<Image align="center" alt={1409} border={false} caption="Using Bulk Actions." title="Scheduling with Bulk Actions.gif" src="https://files.readme.io/671e2fb-Scheduling_with_Bulk_Actions.gif" />

## Scheduling Tests from the Visual Editor

1. Navigate to the <a href="https://app.rainforestqa.com/test" target="_blank">Tests</a> page.
2. Select the test you would like to schedule.
3. Click the arrow next to *Run Test* then select *Schedule using Run Groups*.
4. Add this test to an existing run group, or create a new one.

<Image align="center" alt={2824} border={false} caption="Using the Visual Editor." title="Scheduling using the Visual Editor.png" src="https://files.readme.io/4e01cb8-Scheduling_using_the_Visual_Editor.png" width="smart" />

## Scheduling Tests on the Scheduled Run Groups Page

1. Click the Settings icon (gear) in the navigation bar, then select *[Scheduled Run Groups](https://app.rainforestqa.com/settings/schedules)*.
2. Click **edit** on the run group you want to schedule.
3. Select the days and times you want the tests to run.
4. When you are finished, click the **Save** button.

<Image align="center" alt="Using the Scheduled Run Groups page." border={false} caption="Using the Scheduled Run Groups page." src="https://files.readme.io/a93cca6-Screen_Shot_2023-03-21_at_2.04.31_PM.png" />

> 📘 About Time Zones
>
> * When no time zone has been set for a run group, the time zone is UTC.
> * When a specific time is selected for the run group, UTC is replaced with the chosen time zone.
> * Newly created run groups default to the time zone setting on the <a href="https://app.rainforestqa.com/settings/account" target="_blank">Profile Settings</a> page. However, you can always change the run group’s time zone.
> * If the run group’s time zone is different from the default, the *local time* is displayed as well.
> * If the scheduled time zone observes Daylight Saving Time, any future runs are automatically adjusted.
> * To use a UTC offset, key in <code>etc/gtm</code> in the time zone and select the offset you want to use.

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*