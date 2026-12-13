---
name: sector-holder-flows
description: >
  This skill should be used when the user asks who is buying or selling a
  sector, e.g. "biotech institutional buys/sells", "which funds are exiting
  small-cap tech", or "institutional holder flows in [sector]". Uses
  substantial-holder notices across the sector's companies and answers in
  chat with the trend, sellers, buyers, what it means for raises, and data
  flags.
---

# Sector institutional holder flows (Investair)

Use when asked who is buying or selling a sector (e.g. "biotech institutional buys/sells", "which funds are exiting small-cap tech"). Answer in chat, Minto style: headline answer first, then trend, sellers, buyers, what it means, data flags. Follow the Investair citation rule (superscripts + numbered "Sources — Investair").

Default window: last 12 months for trend, last 3 months for detail. Do not ask for dates.

## Tool constraints (learned the hard way)
- No sector-level holder tool exists: use `run_readonly_sql` on the substantial-holder table joined to the classification table.
- For one manager across the whole market ("what has Regal bought or sold"), use `get_holder_positions(holder=..., view="transactions")` instead of SQL — one call, the shared holder rules already applied. Use it to drill into a buyer or seller from Step 6.
- Aggregate results are capped at 50 rows. Always aggregate in SQL; split detail queries by quarter (or by manager) so no single query returns 50 rows. If a result has exactly 50 rows, assume it was truncated and split again.
- A literal `%` breaks the tool. Use `INSTR(LOWER(col),'x') > 0` instead of LIKE, and `LEFT(report_date,7)` instead of DATE_FORMAT.
- No CTEs; derived tables and window functions (ROW_NUMBER) work.
- Holder `ticker` is lowercase: join on `UPPER(b.ticker)`.
- Classification table is a daily change log: take each ticker's latest row via `JOIN (SELECT ticker, MAX(tag_date) td ... GROUP BY ticker)`, never `tag_date = MAX(tag_date)`.
- Build long SQL once and run it directly; do not write it to a file and read it back.

## Step 1 — Universe
Latest classification per ticker. For biotech use: `sub_industry = 'Biotechnology'` (any sector) OR sector `Pharmaceuticals, Biotechnology & Life Sciences` with sub_industry in (Drug Manufacturers - Specialty & Generic, Pharmaceuticals, Life Sciences, Drug Manufacturers - General, Diagnostics & Research, Not Classified). Add known misclassified names: CYC (radiopharma, tagged Medical Distribution), MAP and IIQ (diagnostics under Health Care Equipment) — state that these were added. Report the universe count.

## Step 2 — Per-document base set
Apply Investair's holder rules (the same as the holder tools):
- Keep only rows that can name a holder: `holding_type IN ('controlled_entity','fund','controller','beneficial_owner')`, or `holding_type = 'parent_entity'` with no `upstream_party`. Counterparty (`associated_entity`), prime-broker, registered-holder and custodian rows are not holders.
- The holder is `party_name` for parent / controller / beneficial-owner rows, and `upstream_party` (else `party_name`) for funds and controlled entities. Map managers (Step 4) on that holder name, not on every `party_name`.
- A `total_voting_power` or `previous_total_voting_power` above 100 is a share count stored in the percent field: leave that notice out of the direction counts and report how many were excluded.

One row per (ticker, document_id): filter `beneficial_owner = 'True'`; take MAX(total_voting_power) as vp and MAX(previous_total_voting_power) as vp_prev; keep report_type, report_date, MAX(annexure_truncated), MAX(prime_broker_clause_detected), and a sample of nature_of_change.

## Step 3 — Classify each notice
**Direction from the numbers, not the label:**
- buy = vp > vp_prev, or 02001 with vp_prev = 0
- sell = vp < vp_prev, or 02003
- 02001 with vp < vp_prev → sell, and flag "label/direction mismatch"
- vp = vp_prev → no move (exclude from counts)

**Securities lending (exclude from manager flows, report the count):** notice is lending if prime_broker_clause_detected = 1, or nature_of_change contains any of: lend, borrow, collateral, obligation to return, prime. Also treat bank/broker legal entities as lending by default (JPMorgan Chase & Co, JPMorgan Chase Bank, J.P. Morgan Securities *, J.P. Morgan Prime, Citigroup Global Markets *, Citibank, UBS AG / UBS Securities, Morgan Stanley & Co, Goldman Sachs & Co / International, Merrill Lynch, Barclays Bank / Capital, BNP Paribas, Bank of New York Mellon custody entities, State Street Bank and Trust).

**Keep the fund-management arms of those groups** (do NOT drop them with the bank): J.P. Morgan Investment Management, JPMorgan Asset Management (UK/Asia), State Street Global Advisors / SSGA (index), Goldman Sachs Asset Management, UBS Asset Management, Morgan Stanley Investment Management.

## Step 4 — Group holder names into managers
Map party_name (case-insensitive substring) → manager → type. Start from this list and extend it; then list every remaining unmapped party with an institutional-sounding name (contains fund, capital, asset, investment, management, partners, super) and either map it or name it in the answer.

| Keyword(s) | Manager | Type |
|---|---|---|
| regal | Regal Partners | active |
| pengana; washington h / soul patt (same notices) | Pengana (Soul Patts associate) | active |
| j.p. morgan investment management; jpmorgan asset management | JPMorgan Asset Mgmt | active |
| highbridge | Highbridge | hedge fund |
| platinum invest | Platinum | active |
| naos | NAOS | active |
| funicular | Funicular Funds | active |
| m&g | M&G | active |
| merchant funds | Merchant Funds Mgmt | active |
| chester asset | Chester Asset Mgmt | active |
| perennial | Perennial | active |
| fil / fidelity | Fidelity | active |
| firetrail | Firetrail | active |
| thorney / tiga | Thorney | active |
| bioscience managers | BioScience Managers | active |
| magellan | Magellan | active |
| first sentier | First Sentier | active |
| challenger / fidante | Challenger/Fidante | active |
| harbour asset / firstcape / jbwere / bnz invest | Harbour/FirstCape/JBWere NZ | active |
| anz new zealand investments | ANZ NZ Investments | active |
| oak capital | Oak Capital | active |
| mercer | Mercer | super/multi-manager |
| insignia / ioof / mlc invest | Insignia/MLC | super/multi-manager |
| retail employees | REST | super |
| aware super; australiansuper; hesta; unisuper; australian retirement trust | (fund name) | super |
| vanguard; blackrock; dimensional; ssga / state street global advisors; charles schwab | (name) | index/passive |
| paradice; australian ethical; perpetual / pendal; l1 capital; acorn; tribeca; ellerston; wilson asset; spheria; microequities; colonial first; lazard; janus; nikko; yarra; ausbil; macquarie (non-bank) | (name) | active |

Private individuals, family trusts and corporate/strategic holders are reported separately as "strategic/private", not as institutions.

## Step 5 — Attribution checks (flag, don't silently trust)
- Same document_id with identical vp under 2+ different managers → one notice, attribution unreliable (often a lending notice listing lenders). Count once; don't credit any manager.
- Associates: when a notice lists another manager as an `associated_entity` under its holder (e.g. Morgan Stanley on MUFG's notice), that manager's interest is inside the holder's figure. Don't count its own notice on the same stock as a separate buy or sell in the same move, and never add the two stakes.
- A "new" holder whose vp_prev equals another manager's latest vp in the same stock within ~5 days → probable misattribution; say so.
- Known gaps: HESTA notices missing Sep-2025 to May-2026; some HESTA and "AUSTRALIANSUPER" (without PTY LTD) rows share document_ids (one notice, two funds).
- Count notices with annexure_truncated = 1 and report it (party lists may be incomplete).

## Step 6 — Outputs
1. Headline: net buyer/seller over 12 months and latest quarter (counts of notices, not dollars), main drivers.
2. Quarterly table for institutions (exclude lending): buys, sells, new positions, exits, managers active, stocks.
3. Sellers and buyers by manager: ticker, start % → latest %, dates. Use (our calculation) for derived figures.
4. Strategic/private flows in one or two lines.
5. "What this means for raises" (our view).
6. Data flags with counts: lending notices excluded, direction mismatches, truncated annexures, unreliable attributions, unmapped institutional names, universe additions/omissions, any 50-row truncation.

Offer to log data-quality issues via log_feedback rather than doing it unasked.

## No advice and Investair first

Follow the `investair-ground-rules` skill. Take every ASX fact from the
Investair connector before any web search, and label anything from the web.
Give no investment advice: never say whether to buy, sell or hold, never
give a price target, and never call a stock cheap, expensive, undervalued,
attractive or similar. Describe valuation only as a comparison with numbers.
