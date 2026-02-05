# How to Edit a Test Using a Past Result

## Overview

When you need to make simple edits to a previously-run test in the Visual Editor, save time by taking a new screenshot directly from freeze frames already captured by Rainforest. Instead of previewing your test in the test editor or manually going through steps on a fresh virtual machine (which can be very time-consuming for long tests), you can use freeze frames captured by Rainforest during a prior automated test run.

## Navigating to a Past Result

There are two way to navigate to a past result:

### Option 1

1. Select **Open** when reviewing a failed test

<Image alt="Select &#x22;Edit tests&#x22; to open the test editor." align="center" src="https://files.readme.io/22a7700-Screenshot_2023-10-26_at_9.22.04_AM.png">
  Select "Open" to open the test editor.
</Image>

2. When navigating from an individual result, you'll automatically be taken to that specific result in the test editor.
3. Use the arrows/click through the steps to navigate between the frames listed along the left side of the screen.

<Image title="hover or use arrows.png" align="center" src="https://files.readme.io/c359111-Screenshot_2023-10-26_at_9.45.11_AM.png" />

### Option 2

1. Open the desired test in the test editor.
2. Select the past result above the virtual machine. This will allow you to create screenshots from freeze frames of that particular result.

<Image alt="Use the &#x22;Past Result&#x22; tab to use images from recently runs." align="center" src="https://files.readme.io/8766549-Screenshot_2023-10-26_at_9.47.13_AM.png" />

3. Use the arrows/click through the steps to navigate between the frames listed along the left side of the screen.

<Image align="center" src="https://files.readme.io/0030160-Screenshot_2023-10-26_at_9.45.11_AM.png" />

## Taking Screenshots Using a Past Result

Editing your test using freeze frames follows the same steps that editing a test via live preview does:

1. Add new steps or update existing steps using the left-side panel.
2. Capture new screenshots using the freeze frame captured during the test run.

<Image title="take new screenshot.png" align="center" src="https://files.readme.io/3269ee8-Screenshot_2023-10-26_at_9.53.05_AM.png" />

3. Save your work and rerun your test

## FAQs

**1. Why are some steps greyed out?**\
They might be greyed out for one of two reasons.

* Rainforest only captures freeze frames for steps that require screenshots. Rainforest does not capture freeze frames when executing actions like "wait" or "press key".
* Steps that didn't execute (i.e. after a failing step) will also be grayed out.

**2. Are all past results available?**\
Yes, any result from a past run (including any past attempt if retries were used) are available.

**3. Can I use past results to edit Reusable Snippets?**\
You can edit Snippets within the context of a parent test using results of that parent test. You won't see the Past Result tab when directly editing Snippets because Reusable Snippets can't be run independently.

**4. Can I use this while editing on a branch?**\
Yes. The Visual Editor is “branch aware.” This allows you to edit a test from a result while working on a branch. Changes you make will only be reflected on that branch.