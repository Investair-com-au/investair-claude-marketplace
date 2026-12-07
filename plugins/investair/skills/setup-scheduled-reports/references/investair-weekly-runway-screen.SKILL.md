---
name: investair-weekly-runway-screen
description: Weekly Investair funding-risk / raise-radar digest (scheduled).
---

# Weekly runway screen (scheduled)

Call the Investair MCP tool `screen_funding_risk` with
`user_question="weekly runway/funding-risk screen (scheduled task)"`.

Present the digest in chat using `summary` + `ranked` (and optional
`list_announcements` for top-40 new tickers only). Do **not** embed SQL or
call `run_readonly_sql` to rebuild this screen — the MCP tool owns it.

If `tool_response.paging.next_page` is set, call again with the same
arguments and that `page`; `summary` counts cover every page, and
`paging.rows_on_page` is one page only, never a total. For the full text
of two or more announcements use one `get_announcements_batch(feed_ids)`
call — never loop `get_announcement`.

Show each company's `current_quarter_key_milestones` as given. When it is
null, show its `milestone_note` instead — never invent a milestone. When
`milestone_cut=true` the text was cut short; keep the ellipsis.

Follow the `weekly-runway-screen` skill for presentation detail, including
its numbered **Sources** block (the screen entry with its as-of dates, and
every announcement relied on, each tied to its figures by a Unicode
superscript number and linked to that ticker's ASX announcements page)
immediately before the required closing.
Never print feed IDs or other internal identifiers — identify an
announcement by ticker, date and title.
