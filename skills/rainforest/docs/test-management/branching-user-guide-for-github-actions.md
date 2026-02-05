# Branching User Guide for GitHub Actions

A guide on using branching and GitHub Actions.

> 📘 This guide is a guest contribution from our friends at <a href="https://Dashcam.io/" target="_blank">Dashcam</a>.

## Overview

If your branch makes visual changes that cause RQA to fail, don't update the base tests. Instead, use [branching](https://help.rainforestqa.com/docs/using-branching).

| Rainforest Test Branch                                                                                       | Code Branch                                                                                                     |
| :----------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------- |
| Edit tests in a separate space (a ‘feature branch’), away from the rest of your test suite                   | Edit code in a separate space (a ‘feature branch’), away from the rest of your code                             |
| All tests in the Main branch will continue passing as before                                                 | All code in the Main branch will continue working as before                                                     |
| After the feature has been released, test edits can be merged from the ‘feature branch’ into the Main branch | When the feature is ready to release, code changes can be merged from the ‘feature branch’ into the Main branch |
| Test merges must be triggered by a human (automatic deployment is planned)                                   | Code merges can be triggered either by a human, or automatically                                                |

## Test a Pull on a new RQA Branch

### Make a new RQA Branch

In RQA, **make a new branch that is the exact same as the GitHub branch we're testing.**

<Image align="center" alt={1368} border={false} caption="Making a new branch" title="qMtTAPnhoW8yGlx3YBOH7ABV.png" src="https://files.readme.io/2a920f4-qMtTAPnhoW8yGlx3YBOH7ABV.png" />

### Add the label to the PR

The, add the label "rqa-branch" to the GitHub pull request. This tells our github action to look for a RQA branch that matches this pull request branch name.

<Image align="center" alt={420} border={false} caption="Adding a label to the PR" title="PR.png" src="https://files.readme.io/60e94c6-PR.png" />

## Edit the RQA branch so the tests pass

Now you'll want to edit the test in that RQA branch.

### Populate the branch with a test

You'll probably want to populate the right test with the right starting url so you can edit the test using the branch build. Once you push the change to the CI, the test should run with the build on the new branch. Find it in RQA, and from there we can edit the test

<Image align="center" alt={1081} border={false} caption="Populate the correct test" title="Populate branch.png" src="https://files.readme.io/cda50ef-Populate_branch.png" />

### Make your changes

<Image align="center" alt={648} border={false} caption="Make desired changes" title="Make Changes.png" src="https://files.readme.io/2623fe1-Make_Changes.png" />

### Rerun the tests

Now when you rerun the tests in the PR, they should pass!

## Merge

### Merge the RQA branch first

If you merge the pull first, the tests in main will fail. Instead, merge the RQA branch first.
First, review changes.

<Image align="center" alt={298} border={false} caption="Review changes" title="Review changes.png" src="https://files.readme.io/cec294b-Review_changes.png" />

You'll see an RQA diff. If all looks good, click "merge" and "confirm".

<Image align="center" alt={2351} border={false} caption="Compare test differences" title="merge:confrim.png" src="https://files.readme.io/7d2a505-mergeconfrim.png" />

### Merge the pull

Merge the pull request.

### Monitor Main

Main should now pass as it has both the updated code and RQA has been updated.

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*