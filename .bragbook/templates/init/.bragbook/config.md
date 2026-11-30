---
owner_name:
owner_name_en:
language: en        # en | zh-CN: language of this library's records, chosen at setup
mentors: []
upstream: oluul/bragbook
upstream_synced:
workflow_version:
privacy_extra: []
privacy_allow: []
---

# bragbook personal settings

This file belongs to this library only and never goes upstream to bragbook. "The user" in the rules means `owner_name`; replies to mentor comments are signed `**Reply from <owner_name> (date)**`.

- `owner_name` / `owner_name_en`: the name the user goes by, and their English name.
- `language`: the language records, templates and the README are written in (`en` or `zh-CN`). Chosen at setup; there is no command to switch it.
- `mentors`: names of known mentors, used to recognize them and sign their comments; new mentors are added after they introduce themselves.
- `upstream`: the upstream bragbook repository.
- `upstream_synced` / `workflow_version`: the upstream commit and version last synced, maintained by `bb-sync`.
- `privacy_extra`: extra private terms (colleague names, internal system names, nicknames, etc.); contributions to upstream are scanned and blocked on them.
- `privacy_allow`: common words wrongly flagged as private.
