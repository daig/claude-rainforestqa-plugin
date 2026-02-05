# How to Categorize Failures

Learn how to use failure categories to provide more meaningful data to your team.

Failure categorization is essential to making sure you get the most information and understanding of your test suite’s health. It also ensures the proper action is taken when a test fails.

## Failure Categories

Following are the six failure categories you can use.

<Table align={["left","left"]}>
  <thead>
    <tr>
      <th>
        Category
      </th>

      <th>
        Description
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td>
        Bug
      </td>

      <td>
        An issue that needs to be addressed. The feature or function doesn’t work as intended.
      </td>
    </tr>

    <tr>
      <td>
        Known Bug
      </td>

      <td>
        A bug that was previously identified.

        * *Note:*\* Use *Bug* to categorize the first instance of the issue and use *Known Bug* for any additional tests or runs that resurface the same known bug.
      </td>
    </tr>

    <tr>
      <td>
        Needs Rewriting
      </td>

      <td>
        The test needs to be updated (rewritten) to match the tested functionality.

        * *Note:*\* If the Test Writing Service is part of your plan, you can rewrite the test yourself or ask Rainforest to rewrite it for you. For more information, see [Using the Test Writing Service](using-the-test-writing-service) .
      </td>
    </tr>

    <tr>
      <td>
        Tester Error
      </td>

      <td>
        The system doesn’t have a bug. Though the instructions were correct, the tester failed the test or didn’t follow the instructions.

        NOTE: This option is only available if the test was run utilizing the Rainforest Tester Community.

        See [Working with Tester Community Results](https://help.rainforestqa.com/docs/working-with-tester-community-results) for more information.
      </td>
    </tr>

    <tr>
      <td>
        Setup
      </td>

      <td>
        There was an issue with the system, such as connectivity or incorrect data.
      </td>
    </tr>

    <tr>
      <td>
        Rainforest Issue
      </td>

      <td>
        There was an issue with Rainforest such as VM issue.
      </td>
    </tr>

    <tr>
      <td>
        Other
      </td>

      <td>
        A catchall category for other items that might have caused the failure.
      </td>
    </tr>
  </tbody>
</Table>

## Accessing Failure Categorization

Failures are highlighted on several pages. You categorize failures either on the **Run Summary** page or the individual **Test result** page.

### The Run Summary Page

The following steps show you how to categorize failures on the **Run Summary** page.
Updating a single test

1. Select a failure *Category* as appropriate
2. Update *Assignee* as appropriate.
3. Provide comments as well to include important details about the failure categorization.

<Image align="center" border={true} src="https://files.readme.io/149e60fce69a96ddadd60d795358c12613c6a9c8c9bce14b55e4610d3359e281-Zight_Recording_2024-12-05_at_02.43.47_PM.gif" className="border" />

Updating multiple tests

1. Select the checkbox next to the tests you want to categorize.
2. Select *Update Failure Category* from Bulk Actions, and select the appropriate option
3. Use Bulk Actions to update any status or comments.
   **Note:** When bulk updating, the information will be applied to all selected tests.

### The Test result Page

1. From the test view, click on a previously failed result indicated by the red X icon.
2. Click the Uncategorized button.
3. Update *Failure Status* to Open.
4. Select a failure *Category* as appropriate
5. Update *Assignee* as appropriate.
6. Provide comments as well to include important details about the failure categorization.

<Image align="center" border={false} src="https://files.readme.io/94daca2-Screen_Shot_2023-10-19_at_6.50.36_PM.png" />

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*