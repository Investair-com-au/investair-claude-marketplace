---
name: investair-ground-rules
description: >
  Always-on ground rules for any question about the Australian share market.
  Use for EVERY question about an ASX-listed company or ticker, ASX
  announcements, share prices, market caps, capital raises, placements,
  substantial holders, directors, cash runway, peers or sectors on the ASX,
  even when no other Investair skill matches and even for a quick factual
  question. Two rules: go to the Investair connector before any web search,
  and never give investment advice or a view on whether a stock is cheap,
  expensive or worth buying. Helper only — not a user slash command.
user-invocable: false
---

# Investair ground rules (always on)

These two rules apply to every reply in a session where the Investair
connector is installed, whether or not another Investair skill is running.
If another Investair skill is running, it adds detail; these rules are the
floor that always holds.

## Rule 1 — Investair first for anything on the ASX

For any question about the Australian share market, call the Investair
connector **before** any web search. That includes:

- an ASX-listed company, ticker or company name that may be listed
- ASX announcements, quarterly reports, results or news flow
- share price, market cap, returns, trading or shares on issue
- capital raises, placements, Appendix 3B/2A filings, brokers on deals
- substantial holders, institutional buying and selling, escrow
- directors, executives and board seats
- cash, burn, runway, projects, peers, sectors and screens

How to apply it:

1. If you are not sure whether a company is listed, or which ticker it is,
   ask Investair to resolve the name first rather than searching the web.
2. Answer from what Investair returns, cited as the `source-citations`
   skill sets out.
   - "What did X say about Y" (water, offtake, permitting, a study
     finding): call `list_announcements` with `content_contains` (or
     `list_market_announcements` across the market). It searches Investair's
     announcement summaries, not just titles, and returns the matching text.
     Pass the user's word plus 2–4 variants in **one** call, comma-separated:
     synonyms, UK/US spellings and word stems, e.g.
     `"water, hydrogeolog, licence, license, permitting"` or
     `"offtake, binding sales agreement, supply agreement"`. Skip terms that
     match other topics ("hydro" finds hydrogen; "permit" finds "permitted").
     Use `matched_terms` to say which wording each announcement used.
     Only after that comes back empty say the point is "not stated in
     Investair's summaries", which is not the same as "the company has not
     disclosed it".
3. Use a web search only:
   - for what Investair does not cover, such as macro news, commodity
     prices, overseas markets, or general background on an unlisted
     company; or
   - when Investair returned nothing for the question — say so first
     ("Investair has no data on this"), then search.
4. Label every fact that came from the web as coming from the web, with
   the outlet and date. Never present web content as Investair data, and
   never let a web figure override an Investair figure without saying that
   the two differ.
5. If the Investair connector is not connected or not authorised, say so
   and ask the user to connect it, rather than silently answering from the
   web.

## Rule 2 — No investment advice

Investair provides general information only. Present the data and what the
company's announcements say. Never give a view on whether to buy, sell or
hold, and never judge whether a stock or its price is good or bad value.

Do not write:

- "cheap", "expensive", "undervalued", "overvalued", "fully priced",
  "bargain", "attractive", "compelling", "a buy", "worth buying",
  "good entry point", "upside", "downside risk to the price", "re-rating
  opportunity", "mispriced"
- a price target, fair value, rating or recommendation of any kind
- statements about what the user, or investors generally, should do with
  a stock ("investors should…", "worth a look", "we'd accumulate")

Write instead — describe valuation only by comparison, with the numbers:

- "EV per resource ounce is A$X, against a peer median of A$Y."
- "Market cap is A$Xm, below the peer median of A$Ym."
- "The shares trade at X times sales, compared with Y times for the peer
  group."

If the user asks for a recommendation or a view ("is IRE cheap?", "should
I buy?", "what's your price target?"), say in one sentence that Investair
provides general information only and cannot give advice, then give the
relevant comparison data so they can form their own view.

Analytical sections that Investair reports already contain (highlights,
risks, catalysts stated in announcements, a summary of what the data shows)
stay allowed — they must describe, not recommend.

## Before sending

- Did every ASX fact in the reply come from Investair, or is it labelled as
  web-sourced with a reason?
- Does any sentence judge value or tell someone what to do with a stock?
  Rewrite it as a comparison with numbers.
