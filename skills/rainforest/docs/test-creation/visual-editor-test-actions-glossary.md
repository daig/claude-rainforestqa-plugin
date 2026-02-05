# Visual Editor Test Actions Glossary

Learn all the ways to interact with an app using your keyboard and mouse.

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

   

  <br />

   

  <br />

  <br />

  <br />

   

  <br />

  <br />

  <br />

  <br />

  <br />

  <br />

  <br />

  /_ Enable text wrapping in the Code Sample widget. _/  
  .cm-s-neo {  
    white-space: break-spaces;  
    word-break: break-word;  
  }

  <br />

  <br />

  <br />

  <br />

  <br />

  <br />

  <br />

  /_ Highlight examples. _/  
  p.example {  
    margin-top: 1em;  
    background-color:  #eeeff1;  
  }  
  ul.example {  
    margin-top: 1em !important;  
    background-color:  #eeeff1;  
  }

  <br />

  <br />

  <br />

  <br />

  <br />

  <br />

  <br />

  /_ Simple lists. _/  
  ul.simple {  
    list-style-type: none;  
  }

  <br />

  <br />

  <br />

  <br />

  <br />

  <br />

  <br />

  /_ Responsive containers for videos. _/  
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

  <br />

  <br />

  <br />

  <br />

  <br />

  <br />

  <br />

  /_ Images and figures. _/  
  img {  
    object-fit: contain;  
  }  
  .figure-shadow img {  
    -webkit-filter: drop-shadow(5px 5px 5px #363636);  
    filter: drop-shadow(5px 5px 5px #363636);  
  }  
  .figure-border img {  
    border: 1px solid #363636;  
  }  
  </style>
  `}
</HTMLBlock>

Visual Editor test steps are built on actions such as *Click*, *Fill*, and *Navigate*. These actions mimic how a  person interacts with your site. Use actions combined with elements to create test steps. Group frequently-used multiple steps into an <Glossary>embedded test</Glossary>.

### What is a Step?

A step begins with an action. Depending on what the action requires, add combinations of options, elements, and values.

For example, *Click* requires an option such as left, right, middle, or hold. And you need to specify which element to click. *Navigate* requires a destination and an option for which browser tab to use, such as *Current*, *New*, or *Incognito*.

<Image title="1.png" alt={1440} align="center" src="https://files.readme.io/3635d23-1.png">
  A step with an action, option, and element.
</Image>

<Image title="image-step-value.png" alt={1440} align="center" src="https://files.readme.io/337df5b-image-step-value.png">
  A step with an action, value, and option.
</Image>

## Actions

Actions represent an activity such as clicking a button or navigating to a URL.

### Options

Options provide additional control over an action. For example, you can further define a click by indicating the left, middle, or right mouse button; or you can click-and-hold. You can navigate to a URL in the *Current* tab, a *New* tab, or an *Incognito* tab.

**Note:** Not all actions have options.

<Image title="image-step--modifiers.png" alt={1440} align="center" src="https://files.readme.io/47ff3d9-image-step--modifiers.png">
  A list of Click options.
</Image>

### Organization

Actions are broken into three sections and are listed alphabetically within each section to make them easy to find and use.

* **Comment.** Provides context and clarity for a step, group of steps, or test.
* **Interact.** A core group of actions that allow interaction with a site or application.
* **Assert.** Confirmation actions that ensure an application is in a specific state.
* **Embed.** Groups of test steps that are frequently run together.

## Comment Action

Comment Action steps are plain-text test steps that don’t execute within a test. Instead, they provide an easy way to share information with other users who read the test. Using comments strategically lets you create tests that are clear and easy to understand so other users can review, debug, and update.

<div class="divTable">
  <div class="divTableHeading">
    <div class="divTableCell" style={{width: '15%'}} />

    <div class="divTableCell" style={{borderRightColor: '#ffffff', textAlign: 'left', paddingLeft: '50px'}}>Comment Action</div>
    <div class="divTableCell"> Action</div>
  </div>

  <div class="divTableBody">
    <div class="divTableRow">
      <div class="divTableCell" style={{borderRightColor: '#ffffff'}}>
        <figure>
          <img src="https://files.readme.io/66c3028-commentsicon1.png" alt="[Observe]" width="50" height="50" />
        </figure>
      </div>

      <div class="divTableCell"><strong>Comment</strong><br />Provides information about the steps or test so others can more easily understand, debug, and update. </div>
      <div class="divTableCell">Does not execute anything.</div>
    </div>
  </div>

  <div class="divTableCaption">Comment action.</div>
</div>

> 👍 Comment Action Best Practices
>
> * Be brief. Comments should be written so others can quickly skim and understand.
> * Use freely but avoid line-by-line comments. Provide enough context so others can easily understand why the test was written that way.
> * Avoid referring to items that might change. For example, don’t reference step numbers or other comments in the test directly.

> 📘 Are Comment Actions Counted Against Usage?
>
> No. Since these steps are “skipped over” in your previews and runs, they don’t count against your usage—and they don’t cost anything.

<br />

## Interaction Action Types

<div class="divTable">
  <div class="divTableHeading">
    <div class="divTableCell" style={{width: '15%'}} />

    <div class="divTableCell" style={{borderRightColor: '#ffffff', textAlign: 'left', paddingLeft: '40px'}}>Interact Actions</div>
    <div class="divTableCell">Options and Values</div>
  </div>

  <div class="divTableBody">
    <div class="divTableRow">
      <div class="divTableCell" style={{borderRightColor: '#ffffff'}}>
        <figure>
          <img src="https://files.readme.io/9d21bc5b30c01bcc5beab022341e2a82e617d56a1b2e7848324709be26046737-action_360.png" alt="[Click]" width="50" height="50" />
        </figure>
      </div>

      <div class="divTableCell"><strong>Click</strong><br /> Clicks the Element.</div>
      <div class="divTableCell">Default: Left Mouse<br />Options: Middle Mouse, Right Mouse, and Hold <br /><br /><strong>Note:</strong> Click-and-Hold requires the number of seconds.</div>
    </div>

    <div class="divTableRow">
      <div class="divTableCell" style={{borderRightColor: '#ffffff'}}>
        <figure>
          <img src="https://files.readme.io/f4ca6c3-close-tab.png" alt="[Close Tab]" width="50" height="50" />
        </figure>
      </div>

      <div class="divTableCell"><strong>Close Tab</strong><br />Closes current browser tab.</div>
      <div class="divTableCell">None</div>
    </div>

    <div class="divTableRow">
      <div class="divTableCell" style={{borderRightColor: '#ffffff'}}>
        <figure>
          <img src="https://files.readme.io/be1f91821d3bbcddd4dbd0bd1f32ae3f49811bc42416a7f6aa6be084545556b9-action-1_360.png" alt="[Double-Click]" width="50" height="50" />
        </figure>
      </div>

      <div class="divTableCell"><strong>Double-Click</strong><br />Double-click the element.</div>
      <div class="divTableCell">None</div>
    </div>

    <div class="divTableRow">
      <div class="divTableCell" style={{borderRightColor: '#ffffff'}}>
        <figure>
          <img src="https://files.readme.io/3c4791207fc9a4c993cc444c8a41cb5a5634f6cf517d55ab8ed512474483797e-action-2_360.png" alt="[Double-Click]" width="50" height="50" />
        </figure>
      </div>

      <div class="divTableCell"><strong>Triple-Click</strong><br />Triple-click the element.</div>
      <div class="divTableCell">None</div>
    </div>

    <div class="divTableRow">
      <div class="divTableCell" style={{borderRightColor: '#ffffff'}}>
        <figure>
          <img src="https://files.readme.io/2a926df-drag-and-drop.png" alt="[Drag-and-Drop]" width="50" height="50" />
        </figure>
      </div>

      <div class="divTableCell"><strong>Drag-and-Drop</strong><br />Drag-and-drop one element to another.</div>
      <div class="divTableCell">None</div>
    </div>

    <div class="divTableRow">
      <div class="divTableCell" style={{borderRightColor: '#ffffff'}}>
        <figure>
          <img src="https://files.readme.io/096a443-fill.png" alt="[Fill]" width="50" height="50" />
        </figure>
      </div>

      <div class="divTableCell"><strong>Fill</strong><br />Clicks into a text field and fills it with the specified content.<br />Combines <strong>Click</strong> and <strong>Type</strong> into a single step.</div>
      <div class="divTableCell">Requires a value.</div>
    </div>

    <div class="divTableRow">
      <div class="divTableCell" style={{borderRightColor: '#ffffff'}}>
        <figure>
          <img src="https://files.readme.io/211a2bd-hover.png" alt="[Hover]" width="50" height="50" />
        </figure>
      </div>

      <div class="divTableCell"><strong>Hover</strong><br />Hovers over the specified element.</div>
      <div class="divTableCell">None</div>
    </div>

    <div class="divTableRow">
      <div class="divTableCell" style={{borderRightColor: '#ffffff'}}>
        <figure>
          <img src="https://files.readme.io/708e906-navigate.png" alt="[Navigate]" width="50" height="50" />
        </figure>
      </div>

      <div class="divTableCell"><strong>Navigate</strong><br />Navigate to the specified URL.</div>
      <div class="divTableCell">Default: Current tab<br />Options: New tab, Incognito tab<br /><br />Requires a value.</div>
    </div>

    <div class="divTableRow">
      <div class="divTableCell" style={{borderRightColor: '#ffffff'}}>
        <figure>
          <img src="https://files.readme.io/ec0c676-press-key.png" alt="[Press Key]" width="50" height="50" />
        </figure>
      </div>

      <div class="divTableCell"><strong>Press Key</strong><br />Press the specified key or key combination.</div>
      <div class="divTableCell">Requires a value.<br />See Press Action Tips below for more information.</div>
    </div>

    <div class="divTableRow">
      <div class="divTableCell" style={{borderRightColor: '#ffffff'}}>
        <figure>
          <img src="https://files.readme.io/f6f551c-refresh.png" alt="[Refresh]" width="50" height="50" />
        </figure>
      </div>

      <div class="divTableCell"><strong>Refresh</strong><br />Refreshes the current page.</div>
      <div class="divTableCell">None</div>
    </div>

    <div class="divTableRow">
      <div class="divTableCell" style={{borderRightColor: '#ffffff'}}>
        <figure>
          <img src="https://files.readme.io/dde96cd-scroll.png" alt="[Scroll]" width="50" height="50" />
        </figure>
      </div>

      <div class="divTableCell"><strong>Scroll</strong><br />Scrolls the page in the specified direction until the element is located.</div>
      <div class="divTableCell">Default: Down<br />Options: Up, Left, Right<br /><br /><strong>Note:</strong> You can execute up to 25 scrolls with a single scroll action.</div>
    </div>

    <div class="divTableRow">
      <div class="divTableCell" style={{borderRightColor: '#ffffff'}}>
        <figure>
          <img src="https://files.readme.io/73053eb-select-new.png" alt="[Select]" width="50" height="50" />
        </figure>
      </div>

      <div class="divTableCell"><strong>Select</strong><br />Selects specified item from the dropdown.</div>
      <div class="divTableCell">Select the dropdown menu, then select the value from the dropdown list.</div>
    </div>

    <div class="divTableRow">
      <div class="divTableCell" style={{borderRightColor: '#ffffff'}}>
        <figure>
          <img src="https://files.readme.io/91b9136-tester-action.png" alt="[Tester Action]" width="50" height="50" />
        </figure>
      </div>

      <div class="divTableCell"><strong>Tester Instuction</strong><br />An action for a human to complete.</div>
      <div class="divTableCell">Requires a value. <br /><br /><strong>Note:</strong> If this action is used, the test is executed by the Tester Community.</div>
    </div>

    <div class="divTableRow">
      <div class="divTableCell" style={{borderRightColor: '#ffffff'}}>
        <figure>
          <img src="https://files.readme.io/7b66a04-type.png" alt="[Type]" width="50" height="50" />
        </figure>
      </div>

      <div class="divTableCell"><strong>Type</strong><br />Types the specified text one character at a time.</div>
      <div class="divTableCell">Requires a value.</div>
    </div>

    <div class="divTableRow">
      <div class="divTableCell" style={{borderRightColor: '#ffffff'}}>
        <figure>
          <img src="https://files.readme.io/0723df4-wait.png" alt="[Wait]" width="50" height="50" />
        </figure>
      </div>

      <div class="divTableCell"><strong>Wait</strong><br />Waits the specified number of seconds.</div>
      <div class="divTableCell">Requires a value.<br /><br /><strong>Note:</strong> Use this if a page requires an excessive amount of time to process a request or update.</div>
    </div>
  </div>

  <div class="divTableCaption">Interact actions.</div>
</div>

### The Press Action

*Press* sends a single key, or a key combination such as <code>Control + C</code>. In addition to keys such as <code>C</code>, <code>A</code>, and <code>V</code>, the following are also available:

* <code>ArrowDown</code>
* <code>ArrowLeft</code>
* <code>ArrowRight</code>
* <code>ArrowUp</code>
* <code>Backspace</code>
* <code>CapsLock</code>
* <code>Delete</code>
* <code>End</code>
* <code>Enter</code>
* <code>Escape</code>
* <code>Home</code>
* <code>PageDown</code>
* <code>PageUp</code>
* <code>Tab</code>
* <code>Space</code>
* <code>Super</code>
* <code> \` </code>
* <code> - </code>
* <code> = </code>
* <code> \[ </code>
* <code> ] </code>
* <code> \ </code>
* <code> ; </code>
* <code> ' </code>
* <code> , </code>
* <code> . </code>
* <code> / </code>
* <code> A </code> through   <code> Z </code>
* <code> 0 </code> through   <code> 9 </code>
* <code> F1 </code> through   <code> F12 </code>

We made pressing keys easy. Start typing in the *Key* field, and the available options appear.

> 📘 Using the <code>Super</code> Key
>
> * Using <code>Super</code> on a Windows VM translates to the <Code>Windows</Code> key.
> * Using <code>Super</code> on a iOS VM translates to the <Code>Command</Code> key.

The *modifier* is an additional key you can apply to the action. Note that it’s optional and should be left blank if not needed. Common modifiers include:

* <code>Alt</code>
* <code>Control</code>
* <code>Shift</code>
* <code>Super</code>

<div class="divTable" style={{width: '75%'}}>
  <div class="divTableHeading">
    <div class="divTableCell" style={{borderRightColor: '#ffffff'}}>Action</div>
    <div class="divTableCell" style={{borderRightColor: '#ffffff'}}>Modifier</div>
    <div class="divTableCell">Key</div>
  </div>

  <div class="divTableBody">
    <div class="divTableRow">
      <div class="divTableCell">New Tab</div>
      <div class="divTableCell"><code>Control</code></div>
      <div class="divTableCell"><code>T</code></div>
    </div>

    <div class="divTableRow">
      <div class="divTableCell">Copy</div>
      <div class="divTableCell"><code>Control</code></div>
      <div class="divTableCell"><code>C</code></div>
    </div>

    <div class="divTableRow">
      <div class="divTableCell">Paste</div>
      <div class="divTableCell"><code>Control</code></div>
      <div class="divTableCell"><code>V</code></div>
    </div>

    <div class="divTableRow">
      <div class="divTableCell">Open File</div>
      <div class="divTableCell"><code>Control</code></div>
      <div class="divTableCell"><code>O</code></div>
    </div>

    <div class="divTableRow">
      <div class="divTableCell">Focus Next</div>

      <div class="divTableCell" />

      <div class="divTableCell"><code>Tab</code></div>
    </div>

    <div class="divTableRow">
      <div class="divTableCell">Focus Previous</div>
      <div class="divTableCell"><code>Shift</code></div>
      <div class="divTableCell"><code>Tab</code></div>
    </div>

    <div class="divTableRow">
      <div class="divTableCell">!</div>
      <div class="divTableCell"><code>Shift</code></div>
      <div class="divTableCell"><code>1</code></div>
    </div>
  </div>

  <div class="divTableCaption">Key combinations.</div>
</div>

<figure class="figure-shadow">
  <img style={{borderRadius: '15px'}} src="https://files.readme.io/3ea6e76-Press_Key_Demo.gif" width="443" height="443" alt="Press Key Demo" />

  <figcaption>Press Key demo.</figcaption>
</figure>

> 👍 Press Action Tips
>
> Create Press actions that mimic the way you  interact with your keyboard.
>
> * When inside a text box, <code>Backspace</code> deletes one character starting at the cursor position.
> * Use <code>Enter</code> instead of <code>Return</code>.
> * You can use <code>Super</code> on Windows tests to act as the <code>Windows</code> key.
> * To zoom a window in or out, use <code>Shift</code> + <code>-</code> and <code>Shift</code> + <code>=</code> respectively.
>
> **Note:** Currently, Rainforest does not support three-key combinations such as <code>Control</code> + <code>Shift</code> + <code>Delete</code>.

## Assertion Actions

Assertions affirm a specific behavior, such as a page loading, an element being present or not, or whether the behavior occurred at all.

<div class="divTable">
  <div class="divTableHeading">
    <div class="divTableCell" style={{width: '15%'}} />

    <div class="divTableCell" style={{borderRightColor: '#ffffff', textAlign: 'left', paddingLeft: '50px'}}>Action Type</div>
    <div class="divTableCell">Assertion Actions</div>
  </div>

  <div class="divTableRow">
    <div class="divTableCell" style={{borderRightColor: '#ffffff'}}>
      <figure>
        <img src="https://files.readme.io/3eb9640-observe.png" alt="[Observe]" width="50" height="50" />
      </figure>
    </div>

    <div class="divTableCell"><strong>Observe</strong><br />Checks whether an element is visible or not.</div>
    <div class="divTableCell">Default: visible<br />Option: Not visible</div>
  </div>

  <div class="divTableRow">
    <div class="divTableCell" style={{borderRightColor: '#ffffff'}}>
      <figure>
        <img src="https://files.readme.io/48ea82a-tester-assertion.png" alt="[Tester Assertion]" width="50" height="50" />
      </figure>
    </div>

    <div class="divTableCell"><strong>Tester Confirmation</strong><br />Ask a question to confirm a behavior.</div>
    <div class="divTableCell">A test that has a <strong>Tester Confirmation</strong> action can only be run by the Tester Community.</div>
  </div>

  <div class="divTableCaption">Assertion actions.</div>
</div>

## Embed

Reusable Snippets are available for use within the current test. Reusable Snippets are alphabetically listed within the Snippets section.

Any test you created in Rainforest can be embedded into any other Rainforest test. Embedding a test is beneficial for frequently used steps, such as logging in or creating an account. For more information, see [Reusable Snippets](https://help.rainforestqa.com/docs/reusable-snippets-in-the-visual-editor).

**Note:** If you previously used custom actions, they now show as embedded tests.

<hr />

*If you have any questions, reach out to us at[support@rainforestqa.com](mailto:support@rainforestqa.com).*