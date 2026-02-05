# Executing Tests Using Specific Geolocations

Learn how to set the geolocation in Visual Editor and Plain-Text Editor tests.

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
    width: 10em;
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

Rainforest servers are housed in Germany and several other locations around the globe. Traffic hitting your sites for testing via Rainforest comes from these locations. You may want to change that for a few reasons. For example, some sites block traffic from certain global regions; or the application adjusts the language or currency based on where it believes the traffic is coming from.

## Routing Tests to Run from a Specific Geographic Location

The default location for Rainforest virtual machines is Germany. However, you can designate a different location using geolocation. To learn how to do that, see [Which IP Addresses Do Rainforest Tests Come From?](which-ip-addresses-do-rainforest-tests-come-from)

You can route traffic to the following locations:

<HTMLBlock>
  {`
  <div class="divTable">
  <div class="divTableHeading">
  <div class="divTableCell" style="border-right-color: #ffffff;">Location</div>
  <div class="divTableCell">IP Address</div>
  </div>
   <div class="divTableBody">
  <div class="divTableRow">
  <div class="divTableCell" style="width: 30%;">Default*</div>
  <div class="divTableCell" style="width: 70%;"><code>178.63.22.133</code><br><code>176.9.32.6</code><br><code>188.40.127.2</code><br><code>188.40.89.135</code><br><code>46.4.94.240</code><br><code>46.4.66.90</code><br><code>5.9.93.73</code><br><code>54.193.132.139</code><br><code>78.46.38.150</code><br><code>78.46.36.58</code><br><code>88.198.26.199</code></div>
     </div></div>
  <div class="divTableBody">
  <div class="divTableRow">
  <div class="divTableCell" style="width: 30%;">United States</div>
  <div class="divTableCell" style="width: 70%;"><code>107.170.58.26</code><br><code>54.193.132.139</code></div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">Canada</div>
  <div class="divTableCell"><code>159.203.36.96</code></div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">Singapore</div>
  <div class="divTableCell"><code>167.71.210.36</code></div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">Australia</div>
  <div class="divTableCell"><code>52.65.93.197</code></div>
  </div>
  </div>
    <div class="divTableCaption">Rainforest IP addresses</div>
  </div>
  `}
</HTMLBlock>

* Most of our default locations route to Germany.

Set the geolocation at the:

* The individual test level
* The run group level
* The account level

## Setting the Geolocation at the Test Level in Visual Editor Tests

1. Navigate to the test you want to edit.
2. Click the Settings icon (gear).
3. Scroll down to Location and select the desired location.
4. Select X next to Setting to close settings.
5. Click “Reset Machine” in the upper right-hand corner of the page.

<Image align="center" alt={1196} border={true} caption="Updating the geolocation in Visual Editor tests." title="upldate location Visual Editor.gif" src="https://files.readme.io/1f64ec1-upldate_location_Visual_Editor.gif" width="80%" />

## Setting the Geolocation at the Test Level in Plain-Text Editor Tests

1. Navigate to the test you want to edit.
2. Click the Edit link next to *Test-Level Run Settings*.
3. In the pop-up, choose the desired location.
4. Click the Save button.

<Image alt={1242} border={false} caption="Updating the geolocation in Plain-Text Editor tests." title="Screen Recording 2022-09-19 at 04.56.53 PM.gif" src="https://files.readme.io/ae20c1b-Screen_Recording_2022-09-19_at_04.56.53_PM.gif" />

> 🚧 Important
>
> * If you set the geolocation at the Run Group Level, you have the option of overriding the *test-level* geolocation.
> * The IP address of the selected location must be <Anchor label="whitelisted" target="_blank" href="which-ip-addresses-do-rainforest-tests-come-from">whitelisted</Anchor> .

## Setting the Geolocation at the Run Group Level

1. Click the Tests icon (paper) in the navigation bar, then select *Run Groups* on the top navigation.
2. Select the run group you want to edit.
3. Select Edit next to Settings.
4. Click Additional Options in the **Edit Run Group** modal.
5. Select the desired location in the *Where should your traffic be routed through?* dropdown.
6. Click the back arrow in the **Additional Options** modal.
7. Click Update.

<Image alt={1198} border={false} caption="Updating the geolocation at the run group level." title="Update Location in Run Group.gif" src="https://files.readme.io/5e5422b-Update_Location_in_Run_Group.gif" />

**Note:** If *Use individual test settings for this run group* is enabled, the test-level geolocation and browser selection for individual tests are used and cannot be edited. Unselect the option to make changes at the run group level.

<Image alt={456} border={false} caption="Enabling individual settings for the run group." title="3.gif" src="https://files.readme.io/111e906-3.gif" />

## Setting the Geolocation at the Account Level

To set a default location for all test runs at the account level, contact our Support team.

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*