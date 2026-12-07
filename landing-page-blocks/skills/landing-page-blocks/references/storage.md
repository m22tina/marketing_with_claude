# Shared library storage

`settings.json → library_storage` is chosen at setup: `"git"` or `"notion"`.

## Git (GitHub, GitLab, Bitbucket)
- **Sync first:** `git pull` before building or saving.
- **Save:** after `tools/save.py`, commit the section folder, `LIBRARY.md` and `library.json`.
  - `save_mode: "direct"` → commit to `branch` and push.
  - `save_mode: "pull-request"` → push a branch `section/<id>-v<version>` and open a pull request with the previews.
- **Clash:** if the push is rejected or the pull shows the same section changed, keep theirs, save yours with
  `--variant-of`, push, and tell the user.
- Commit messages: `section: <id> v<version> – <change>`, `page: <page> – <change>`, `brand: <change>`.
- Never commit secrets, form keys or personal data from test submissions.
- Routes: local clone in a connected folder (user's own Git login) → repository website in ~~browser → zip.

## Notion only (no Git)
One database = the library. One row per section (one-offs are not added).

| Field | Type | Value |
| --- | --- | --- |
| Section | Title | block.json `name` |
| Section ID | Text | `block_id` (hero-a, hero-a2…) |
| Section type | Select | Header, Hero, Trust bar, Lead form, How it works, Features, Reviews, Pricing, FAQ, Final CTA, Footer, Other |
| Variant | Text | `variant` |
| Variant of | Text | `variant_of` |
| Campaign fit | Multi-select | Search ads, Social ads, Brand, Email, All |
| Status | Select | Approved, Live, Retired |
| Version | Text | `version` |
| Approved by / Approved on | Text / Date | from `approval` |
| Design decisions | Text | one line per decision: `decision — why` |
| Primary CTA / Secondary CTA | Text | from `ctas` |
| Images needed | Text | `slot · ratio · subject` per slot |
| Files | Files | block.html, block.json (code is attached as files, not pasted, to avoid Notion's text limits) |
| Preview | Files | preview-desktop.png |

- **Sync first:** query the database and download every row's files into `blocks/<type>/<id>/`, then run index.py.
- **Save:** create or update the row with the files attached (Notion file upload).
- **Clash:** before saving, re-read the row's last-edited time. If it changed since you synced, save yours as a
  variant (new row) and tell the user.

When Git is the storage, Notion can still be a **catalogue**: same fields, but Files replaced by a Repository link.

## Moving from Notion to Git later
1. Create the repository and clone it into the project folder.
2. Download every row's files into `blocks/<type>/<id>/` (keep ids, versions, approval records and history).
3. Run `tools/index.py`, commit everything with `library: import from Notion`, push.
4. Set `library_storage` to `"git"`, fill `git.repo_url`, and switch the Notion database to catalogue mode
   (replace Files with a Repository link per row).
