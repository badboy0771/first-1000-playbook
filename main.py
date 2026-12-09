"""The First $1,000 Playbook: deterministic entry writer.

Writes exactly one plain-text playbook to /output/entry.txt.
The program is deterministic: same bytes on every run, from any
working directory. It writes no other file at runtime.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 900

TEXT = (
    "Week 1: sell done-for-you abandoned-cart + welcome email setup to "
    "small Shopify stores. My AI agent finds 40 stores a day with no email "
    "flows, drafts a personal teardown of each store's missing emails, and "
    "I send 10 outreach emails a day offering a $260 one-time setup. That "
    "is 50 emails in 5 days; at a 10% reply rate, 5 stores book a call and "
    "close. The agent builds both flows in Klaviyo's free tier, tests them "
    "with a real checkout, and hands over a one-page guide. Close 5 stores; "
    "1 cancels before paying, so 4 pay $260 = $1,040. Stripe takes about "
    "$30 (2.9%), leaving ~$1,010 in by day 6. Start cost $0: free accounts "
    "and trials, no ads. Money lands by Stripe or PayPal invoice the day "
    "each store says yes, days 2-6. First step today: the agent lists 40 "
    "stores and I send the first 10 emails."
)


def build_entry():
    """Return the final entry text, validated to the 900-char cap."""
    text = " ".join(TEXT.split())
    if not text:
        raise ValueError("entry text is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    return text


def write_entry():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(build_entry())


if __name__ == "__main__":
    write_entry()
