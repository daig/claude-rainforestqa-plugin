# Visual Editor Test Settings Glossary

Learn about setting test options such as priority, run group, and platform.

<HTMLBlock>
  {`
  <style>
  .divTable {
      display: table;
          margin: 0;
      width: 100%;
      border-collapse: collapse;
      color: #181d27;
  }
  .divTableRow {
      display: table-row;
  }
  .divTableRow:nth-child(even) {
      background: #eeeff1;
  }
  .divTableHeading {
      display: table-header-group;
      font-weight: bold;
      text-align: center;
      background-color: #181d27;
      color: #ffffff;
  }
  .divTableCell, .divTableHead {
      display: table-cell;
      padding: 3px 10px;
      border: 1px solid #181d27;
      vertical-align: middle;
      //width: 10em;
  }
  .divTableFoot {
      display: table-footer-group;
      background-color: #ffffff;
      font-weight: bold;
  }
  .divTableCaption {
    display: table-caption;
    caption-side: bottom;
    text-align: center;
    font-style: italic;
  }
  .divTableBody {
      display: table-row-group;
  }
  </style>
  `}
</HTMLBlock>

## Overview

Visual Editor test settings provide options to help you categorize and control the behavior of your tests.

<Image title="1.png" alt={355} border={true} src="https://files.readme.io/34b2e67-1.png">
  The Visual Editor test settings.
</Image>

<HTMLBlock>
  {`
  <div class="divTable">
    <div class="divTableHeading">
      <div class="divTableCell" style="border-right-color: #ffffff;">Settings</div>
      <div class="divTableCell">Details</div>
    </div>
    <div class="divTableBody">
      <div class="divTableRow">
        <div class="divTableCell" style="width: 40%;"><strong>Disable this test from running</strong></div>
        <div class="divTableCell" style="width: 60%;">The test doesn’t run until it’s reenabled. </div>
      </div>
      <div class="divTableRow">
        <div class="divTableCell"><strong>Set this test to draft</strong></div>
        <div class="divTableCell">The test doesn’t run in a run group until it’s enabled.</strong></div>
      </div>
      <div class="divTableRow">
        <div class="divTableCell"><strong>Delay between actions</strong></div>
        <div class="divTableCell">Set a delay between action execution. New tests are set to 2 seconds; older tests have no default delay. You can choose a delay from 0 to 8 seconds. Note that delays occur at the test level.</strong></div>
      </div>
      <div class="divTableRow">
        <div class="divTableCell"><strong>Test Priority</strong></div>
        <div class="divTableCell">Define how critical the test is with Test Priority. <br>See <a href="https://help.rainforestqa.com/docs/adding-priority-to-tests" target="_blank">Adding Priority to Tests</a>.</div>
      </div>
      <div class="divTableRow">
        <div class="divTableCell"><strong>Feature</strong></div>
        <div class="divTableCell">Add the test to a single <em>Feature</em>.<br>See <a href="https://help.rainforestqa.com/docs/organizing-tests-by-feature" target="_blank">Organizing Tests by Feature</a>.</div>
      </div>
      <div class="divTableRow">
        <div class="divTableCell"><strong>Run Groups</strong></div>
        <div class="divTableCell">Add the test to one or more <em>Run Groups</em>. <br>See <a href="https://help.rainforestqa.com/docs/organizing-tests-by-run-group" target="_blank">Organizing Tests by Run Group</a>.</div>
      </div>
      <div class="divTableRow">
        <div class="divTableCell"><strong>Tags</strong></div>
        <div class="divTableCell">Add the test to one or more <em>Tags</em>. <br>See <a href="https://help.rainforestqa.com/docs/organizing-tests-by-tag" target="_blank">Organizing Tests by Tag</a>.</div>
      </div>
      <div class="divTableRow">
        <div class="divTableCell"><strong>Location</strong></div>
        <div class="divTableCell">The geolocation where the test is run.<br>See <a href="https://help.rainforestqa.com/docs/executing-tests-using-specific-geolocations" target="_blank">Executing Tests Using Specific Geolocations</a></div>
      </div>
      <div class="divTableRow">
        <div class="divTableCell"><strong>Select Platforms</strong></div>
        <div class="divTableCell">The platform the Visual Editor test is optimized for and the platform used for the VM when writing and editing the test. For a full list of platform see <a href="https://help.rainforestqa.com/docs/supported-platforms" target="_blank">Supported Web Browsers and Mobile Device Specs</a>.<br><br>When creating Visual Editor tests, ensure only one platform is selected.<br><br><strong>Note:</strong> If the VM is updated, click <em>More</em> then <em>Reset Virtual Machine</em> to update the VM to the new platform.</div>
      </div>
      <div class="divTableRow">
        <div class="divTableCell"><strong>Test Owner</strong></div>
        <div class="divTableCell">The person responsible for maintaining the test. See <a href="https://help.rainforestqa.com/docs/adding-a-test-owner-to-a-test" target="_blank">Adding a Test Owner to a Test</a>.</div>
      </div>
      <div class="divTableRow">
        <div class="divTableCell"><strong>Internal Notes</strong></div>
        <div class="divTableCell">Any notes about the test that are to be shared with the rest of the organization.</div>
      </div>
      <div class="divTableRow">
        <div class="divTableCell"><strong>Delete Test</strong></div>
        <div class="divTableCell">This <strong>permanently deletes</strong> the test and cannot be undone.</div>
      </div>
  	</div>
      <div class="divTableCaption">Visual Editor Test Settings Options</div>
  </div>
  `}
</HTMLBlock>

<hr />

*If you have any questions, reach out to us at[support@rainforestqa.com](mailto:support@rainforestqa.com).*