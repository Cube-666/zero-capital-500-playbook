#!/usr/bin/env python3
"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt.

One solo developer, $0 upfront, an AI coding assistant, and three
pay-on-completion gigs that sum to $500 inside 72 hours. The playbook
text is capped at 1000 characters, as the bounty gate requires.
"""

import os

PLAYBOOK = (
    "$0 upfront, AI assistant, $500/72h, pay-on-completion via free "
    "Stripe/Wise link. H0-2 AI-build on free Vercel: dentist booking, "
    "Shopify cart-email, fast realtor listing demos; screenshot. "
    "1) $150, H2-8, Google Maps 'dentist [city]': email 40 no-booking "
    "owners: 'Dr [Name], after-hours patients can't book: [demo] is your "
    "booking page+SMS reminders, live tomorrow, $150, pay when it works. "
    "Connect your calendar?' Build 3h, ship H24, collect $150. "
    "2) $150, H8-14, r/shopify: DM 40 stores with abandoned-cart posts: "
    "'Saw your lost-checkout post—tonight I install 3 cart-recovery "
    "emails, $150, pay after a test order triggers them. Store URL?' "
    "Ship H36, collect $150. "
    "3) $200, H14-20, X 'realtor website slow': DM 40 realtors: 'Your "
    "listings load 6s on mobile; buyers bounce. Under 2s+lead form in "
    "24h, $200, pay after PageSpeed proof. Start?' Ship H60, collect "
    "$200. H20-72: +24h follow-up 'Closing this slot tonight—want it?'; "
    "replace no-replies from same lists; ship, send link. "
    "150+150+200=$500."
)


def output_path() -> str:
    """Prefer /output/entry.txt; fall back beside this file locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", "entry.txt")
        with open(probe, "a", encoding="utf-8"):
            pass
        return probe
    except OSError:
        return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


GIG_PRICES = (150, 150, 200)  # dentist, Shopify, realtor — sums to $500


def main() -> None:
    text = PLAYBOOK.strip()
    assert sum(GIG_PRICES) == 500, GIG_PRICES
    assert 1 <= len(text) <= 1000, f"playbook is {len(text)} chars (limit 1000)"
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
