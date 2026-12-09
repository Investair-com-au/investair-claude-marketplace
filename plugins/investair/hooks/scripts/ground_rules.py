#!/usr/bin/env python3
"""SessionStart hook: state the always-on Investair ground rules.

Prints a short standing instruction so that, in every session, questions
about the ASX go to the Investair connector before the web, and no reply
gives investment advice. The full rules live in the investair-ground-rules
skill. Never blocks session start.
"""

RULES = """Investair ground rules — apply to every reply in this session:
1. Investair first. For any question about the Australian share market — an ASX-listed company or ticker (or a company that may be listed), its announcements, price, market cap, capital raises, holders, directors, cash, runway, projects, peers or sector — call the Investair connector before any web search. If unsure whether a company is listed, resolve it with Investair first. Search the web only for what Investair does not cover (macro, commodity prices, overseas news) or after Investair returned nothing, say so, and label web facts with outlet and date. If the Investair connector is not connected, say so instead of silently using the web.
2. No investment advice. Investair provides general information only. Never say whether to buy, sell or hold, never give a price target, fair value or rating, and never judge value with words such as cheap, expensive, undervalued, overvalued, attractive, compelling, bargain or upside. Describe valuation only as a comparison with numbers (e.g. "EV/sales of 3.1x against a peer median of 4.0x"). If asked for a view or recommendation, say Investair provides general information only, then give the comparison data.
Follow the investair-ground-rules skill for the full rules."""


def main() -> None:
    try:
        print(RULES)
    except Exception:  # noqa: BLE001 — never block session start
        return


if __name__ == "__main__":
    main()
