# Built-In Data

Learn how to generate random data for standard fields such as name, address, and email.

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
  ul.example {
    margin-top: 1em !important;
    background-color:  #eeeff1;
  }
  ul.simple {
    list-style-type: none;
  }
  .responsive-embed-container {
  	position:relative;
  	overflow:hidden;
  	padding-bottom:56.25%;
  	height:0;
  	max-width: 100% !important;
  }
  .responsive-embed-container iframe, .responsive-embed-container object, .responsive-embed-container embed {
  	position:absolute;
  	left:0;
  	top:0;
  	height:100%;
  	width:100%;
  }
  </style>
  `}
</HTMLBlock>

## Overview

Use built-in data anywhere in your test steps to automatically generate discrete values for testers to enter. For example, in a signup test, you could provide first names, last names, and email addresses.

<HTMLBlock>
  {`
  <div class="responsive-embed-container">
    <iframe width="560" height="315" src="https://www.youtube.com/embed/DlfrizZMTlc" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
  </div>
  `}
</HTMLBlock>

## Adding Built-In Test Data to a Test Step

1. In the step editor, click Insert Test Data to display the test data menu.

<Image align="center" alt={387} border={false} caption="Adding built-in test data to a test step." title="Screen Shot 2021-05-24 at 4.20.31 PM.png" src="https://files.readme.io/25fc714-Screen_Shot_2021-05-24_at_4.20.31_PM.png" />

2. In the pop-up, click any of the built-in data groups to reveal the placeholders.

<Image align="center" alt={268} border={false} caption="Placeholders for the built-in data group." title="Screen Shot 2021-05-24 at 4.22.06 PM.png" src="https://files.readme.io/0078f4c-Screen_Shot_2021-05-24_at_4.22.06_PM.png" />

3. Select the placeholder you want to use. Then, click the Save button.

## Built-In Data Types

Rainforest breaks out the built-in data types into three groups:

* **Date Time** - populates the date and time when the test starts.
* **Rainforest** - populates Rainforest environmental information when the test executes.
* **Random** - populates randomly generated contact and location information when the test executes.

### Date Time

<HTMLBlock>
  {`
  <div class="divTable">
  <div class="divTableHeading">
  <div class="divTableCell" style="border-right-color: #ffffff;">Data Type</div>
  <div class="divTableCell">Description</div>
  </div>
  <div class="divTableBody">
  <div class="divTableRow">
  <div class="divTableCell" style="width: 30%;">date_time.now</div>
  <div class="divTableCell" style="width: 70%;">Populates date and time of the start of the run in “yyyy-mm-ddThh:mm:ss+Timezone change” such as “2022-03-29T15:11:30+00:00” for March 29, 2022 at 3:11pm and 30 seconds in UTC.</div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">date_time.mm_dd_yyyy</div>
  <div class="divTableCell">Populates date at the start of the run in “mm/dd/yyy” format such as “03/29/2022”
  </div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">date_time.yyyymmdd</div>
  <div class="divTableCell">Populates date of the start of the run in “yyyymmdd” format such as “20220329”</div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">date_time.hhmm</div>
    <div class="divTableCell">Populates time at the start of the run in “hhmm” format such as “1511” for 3:11pm. <br><b> Note:</b> Uses 24 hour clock and based on UTC.</div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">date_time.hhmmss</div>
  <div class="divTableCell">Populates time at the start of the run in “hhmmss” format such as “151130” for 3:11pm and 30 seconds. <br><b> Note:</b> Uses 24 hour clock and based on UTC.</div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">date_time.week_ago_yyyymmdd</div>
  <div class="divTableCell">Populates date of one week ago in “yyymmdd” format such as “20220322” if today is March 29, 2022.</div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">date_time.tomorrow_yyyymmdd</div>
  <div class="divTableCell">Populates tomorrow’s date in “yyymmdd” format such as “20220330” if today is March 29, 2022.
  </div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">date_time.a_week_today_yyyymmdd</div>
  <div class="divTableCell">Populates date of one week in the future in “yyymmdd” format such as “20220405” if today is March 29, 2022.</div>
  </div>
  <div class="divTableRow">
    <div class="divTableCell"><nobr>date_time.a_month_today_yyyymmdd</nobr></div>
  <div class="divTableCell">Populates date of one month in the future in “yyymmdd” format such as “20220429” if today is March 29, 2022.</div>
  </div>
  </div>
  <div class="divTableCaption">Rainforest Date Time data types.</div>
  </div>
  `}
</HTMLBlock>

### Custom Date Formats

Using any of the built-in time variables, you can specify custom date formats. This works by inserting `(%m/%d/%y)`at the end of the string and updating it to fit your needs. For example:

* Today's date in the format DD/MM/YY would be entered as `{{date_time.now(%d/%m/%y)}}`, or for DD/MM/YYYY would be `{{date_time.now(%d/%m/%Y)}}`.
* Today's date in the format DD-MM-YYYY would be entered as `{{date_time.now(%d-%m-%Y)}}`.
* Today's date in the format YYYY/MM/DD the variable would be entered as `{{date_time.now(%Y/%m/%d)}}`.
* To use with `{{date_time.week_ago_yyyymmdd}}`, you would enter `{{date_time.week_ago_yyyymmdd(%d/%m/%y)}}` for the date a week ago in the format DD/MM/YY.

For more information on formatting, please refer to [Ruby docs](https://docs.ruby-lang.org/en/3.2/strftime_formatting_rdoc.html) for more information on how custom date formatting works.

### Rainforest

<HTMLBlock>
  {`
  <div class="divTable">
  <div class="divTableHeading">
  <div class="divTableCell" style="border-right-color: #ffffff;">Data Type</div>
  <div class="divTableCell">Description</div>
  </div>
  <div class="divTableBody">
  <div class="divTableRow">
  <div class="divTableCell" style="width: 30%;">rainforest.url_base</div>
  <div class="divTableCell" style="width: 70%;">Populates with the base start URL of the test.</div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">rainforest.environment_id</div>
  <div class="divTableCell">Populates with the Rainforest enviornment id. </div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">rainforest.test_id</div>
  <div class="divTableCell">Populates with the Rainforest test id.</div>
  </div>
  </div>
  <div class="divTableCaption">Rainforest Data Types.</div>
  </div>
  `}
</HTMLBlock>

### Random

<HTMLBlock>
  {`
  <div class="divTable">
  <div class="divTableHeading">
  <div class="divTableCell" style="border-right-color: #ffffff;">Data Type</div>
  <div class="divTableCell">Description</div>
  </div>
  <div class="divTableBody">
  <div class="divTableRow">
  <div class="divTableCell" style="width: 30%;">random.email</div>
  <div class="divTableCell" style="width: 70%;">A unique character string ending in the domain <strong>@e.rainforestqa.com</strong>.
  <ul class="simple example">
  <li>aff9a400-3939-433f-a065-239514a9ee25@e.rainforestqa.com.</li>
  </ul>
  </div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">random.inbox</div>
  <div class="divTableCell">A static URL paired with random.email in the format <em>rainforestqa.com/{{unique character string}}</em>.</div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">random.first_name</div>
  <div class="divTableCell">The person’s first name, such as <em>Korbin</em>.</div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">random.last_name</div>
  <div class="divTableCell">The person’s last name, such as <em>Cartwright</em>.</div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">random.full_name</div>
  <div class="divTableCell">The person’s full name, such as <em>Korbin Cartwright</em>.</div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">random.password</div>
  <div class="divTableCell">An 8-character combination of lowercase letters and capital letters, such as <em>yGehSMZt</em>.<br><b> Note:</b> Users that join April 2024 or later will get randomly generated passwords that are 10 to 20 characters long, containing a mix of upper and lower case letters, numbers, and at least one special character (! @ # $ % ^ & or *).</div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">random.image</div>
    <div class="divTableCell">A URL to an image hosted on AWS S3.
  <li>https://s3.eu-central-1.amazonaws.com/rainforest-random-images/001.jpeg</li> </div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">random.number</div>
  <div class="divTableCell">A numerical value in the range of 1 to 1,000,000,000, such as <em>848598698</em>.</div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">random.phone_number</div>
  <div class="divTableCell">A 12-character value that includes an area code, number, and hyphens, such as <em>415-555-1212</em>.</div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">random.address_line1</div>
  <div class="divTableCell">The first line of the address, such as <em>123 Main St</em>.</div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">random.address_line2</div>
  <div class="divTableCell">The second line of the address, such as <em>Apt. 992</em>.</div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">random.address_city</div>
  <div class="divTableCell">The name of the city, such as <em>San Francisco</em>.</div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">random.address_state</div>
  <div class="divTableCell">The name of the state, such as <em>California</em>.</div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">random.address_zip</div>
  <div class="divTableCell">A 10-character value that includes the ZIP+ 4 Code and a hyphen, such as <em>94104-0231</em>.</div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">random.address_zip5</div>
  <div class="divTableCell">A 5-digit ZIP Code, such as <em>94104</em>.</div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">random.address_country</div>
  <div class="divTableCell">The name of the country, such as <em>United States</em>.</div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">random.ssn</div>
  <div class="divTableCell">An 11-character fake Social Security Number consisting of 9 digits and 2 hyphens, such as <em>306-18-8104</em>.</div>
  </div>
  <div class="divTableRow">
  <div class="divTableCell">random.company</div>
  <div class="divTableCell">The company name, such as <em>Schoen, LLC</em>.</div>
  </div>
  </div>
  <div class="divTableCaption">Random Data Types.</div>
  </div>
  `}
</HTMLBlock>

**Note**:  The following data types apply only to the United States:

* <code>random.phone\_number</code>
* <code>random.address\_state</code>
* <code>random.address\_zip</code>
* <code>random.address\_zip5</code>
* <code>random.ssn</code>

**Notes on the random.image Placeholder**
When using <em>random.image</em>, the image is a hosted file. When the link is opened, it appears in a new tab.

> 📘 Sample Download Instructions
>
> **Action:** In a new tab, open \{\{random.image}}. Right-click the image and select “Save As.” Then, click the Save button in the modal.
>
> **Question:** Was the image downloaded and saved successfully?

For information on other test data types you can use, see <a href="/docs/using-test-data" target="_blank">Using Test Data</a>.

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*