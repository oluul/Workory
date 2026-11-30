## Why

<!-- What problem did a user hit, or what gets better for them? Do not quote any personal material. -->

## Changes

<!-- Which files changed and what you did. -->

## Impact on existing users

<!-- Is it breaking? Does existing data need migrating? Are the migration steps written into a **Migration:** note in CHANGELOG.md? -->

## Verification

- [ ] `python3 .workory/scripts/check.py` passes
- [ ] English and Chinese versions changed together (skills, templates, README, guide, vocabulary)
- [ ] Facts and privacy still hold: drafts are not stored as facts, nothing invented, private stays private
<!-- Other testing: a simulated library, a real agent run (which tool and model), what was not tested -->

## Privacy

- [ ] Ran `python3 .workory/scripts/workory.py privacy`; no names, mentor names, companies, contact details or other personal information
