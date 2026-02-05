# How to Run a Test Using Your On-Prem Crowd

Learn how to add team members and configure Rainforest for on-prem testing.

## Adding On-Prem Testers to Your Account

It’s important to note that On-Prem is a *feature upgrade*. To enable this feature, contact [support@rainforestqa.com](mailto:support@rainforestqa.com) or your customer success manager.

To get started, you must set up the team members responsible for conducting application testing. You can invite users to become part of your on-prem team via the <a href="https://app.rainforestqa.com/settings/team" target="_blank">Team Settings</a> page. To get to the **Team Settings** page, navigate to Settings > Team > Your Team.

<Image alt={1943} border={false} caption="Setting up your on-prem tester team." title="onprem1.png" src="https://files.readme.io/f879832-onprem1.png" />

From this page, you can invite team members to be part of your on-prem team.

**Note:** Even if a user already has access to Rainforest, they require an invitation to join the on-prem tester team to execute on-prem tests.

To add a user, do the following:

1. Go to the “Invite a Tester” section at the bottom of the page.
2. Key in the *name* and *email address*.
3. Click the Invite Tester button.

When the team member is added, they receive an email similar to the one below, where they are asked to set up their testing profile.

<Image alt={470} border={false} caption="A sample email invitation." title="2.png" src="https://files.readme.io/e45c3b7-2.png" />

## Running a Test Using Your On-Prem Crowd

Now that the on-prem testers have access to their dedicated on-prem account, you can start runs using the on-prem crowd.

1. Navigate to the test you want to run.
2. Click the Run button in the upper right-hand corner of the page.
3. Under “How this run will be executed,” click Change.
4. Select “On-Premise Testers.”
5. Click the Back button and select any additional options for the run, such as environment and platforms.
6. Click the Start Run button.

<Image align="center" alt={883} border={false} caption="The New Run modal with “On-Premise Testers” selected." title="onprem2.png" src="https://files.readme.io/2a060a4-onprem2.png" width="smart" />

After the run is confirmed, a notification to each member of the on-prem team is sent to their respective inboxes. Once received, they can enter their job portal and begin executing the test in the same manner as our global test crowd.

<Image alt={1096} border={false} caption="The On-Prem Tests page." title="3.png" src="https://files.readme.io/cb3fe3d-3.png" />

Like tests run using our Tester Community or Automation Service, the results are aggregated and stored in the Rainforest application.

### Things to Remember

On-Prem provides your team with many benefits, such as on-demand access to Rainforest’s virtual machines and the ability to use Rainforest as a de-facto test case management tool. There are a few things to keep in mind, though.

* When you initiate a run, the test is distributed to your entire on-prem team.
* It’s critical to include internal processes to establish which team member is responsible for which test and the expected turnaround time.
* Traditional Tester Community tests require a minimum of two testers to complete each case. However, only one tester needs to complete an on-prem test for the results to be returned.
* One job is created per browser being tested. For example, suppose Chrome, Firefox, Edge, and Safari are selected for one test. In that case, 4 individual jobs are created when the test is run.

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*