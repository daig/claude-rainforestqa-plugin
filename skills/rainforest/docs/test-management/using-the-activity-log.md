# Using the Activity Log

See who has created, edited, archived, disabled, or deleted tests or snippets in Rainforest.

# Overview

The activity log is designed to provide transparency for changes made to your Rainforest QA test suite. You can see who has created, edited, archived, disabled, or deleted tests or snippets.

## Activities that will be included:

* Create: When a test or snippet is newly created.
* Edit: When a test or snippet is updated.
* Archive/Unarchive: When a test or snippet is archived or restored.
* Delete: When a test or snippet is permanently removed.
* Disable/Enable: When a test or snippet is disabled or re-enabled.
* Set to Draft/Enable: When a test is moved to draft status or enabled.

<Image align="center" className="border" border={true} src="https://files.readme.io/da09bb6da1bb14040933db7e0683fafc91b29e6a173cd8c0620012b8ee191782-Screen_Shot_2025-01-29_at_3.10.48_PM.png" />

You can filter the activity log by person, activity, date range, or branch.

<Image align="center" className="border" border={true} src="https://files.readme.io/4db916aa26ad4fe71db92ec7e3354fdb2880f1eff81f8c3d5e1808fafe53eff4-Zight_Recording_2025-01-29_at_03.12.12_PM.gif" />

## Activities not included

This is not a comprehensive list of all the things done in Rainforest QA. There aren't any activities related to runs or settings.

# FAQs and Disclaimers

1. Are events duplicated when merging branches?

No, events won't be duplicated when branches are merged. For example, if a test is created on a branch, we log that event. However, we do not duplicate the event as a “creation” on the main branch after the branch is merged.

2. How far back does the log show events?

Edit events are logged starting February 2024, but all other events are logged starting January 2025 onwards.

3. How are edit events displayed?

Edit events are consolidated to reduce noise. If a single test is edited by the same person on the same day without interruptions (e.g., another user editing that test), we show it as a single event.

Edits made by the Rainforest self-healing feature will be included in the activity log.