"""72-Hour Zero-Capital $500 Playbook.

Writes one short, specific playbook to /output/entry.txt: a solo developer
with $0 upfront capital and an AI coding assistant earns a first $500 in
72 hours, paid on completion, via 10 x $50 Shopify checkout-button fixes.
"""

import os

PLAYBOOK = (
    "72H, $0 to $500: 10 x $50 Shopify checkout-button fixes. "
    "HOURS 0-4: create a Fiverr gig, 'I fix your broken Shopify checkout "
    "button in 24h - $50'. Buyer: a Shopify store owner losing sales. "
    "Find them on Fiverr Buyer Requests and search 'Shopify checkout "
    "broken'; send 20 a day: 'Hi - your checkout button fails on mobile. "
    "I fix it in 24h for $50, you pay only when it works. Want a free "
    "2-min Loom check first?' HOURS 4-24: close the first 2 buyers "
    "($100). Deliverable: a working button + a 1-min Loom video of a "
    "test order completing; Fiverr escrow releases on delivery. "
    "HOURS 24-48: 3 more on Upwork ($150), same script, proposal titled "
    "'Checkout fixed in 24h or you pay $0'. HOURS 48-72: 5 WordPress "
    "speed fixes - image compression + caching - ($250) upsold to the "
    "same buyers. Total: 2+3+5 = 10 "
    "fixes = $500. The AI assistant writes the code; Loom's free tier "
    "records the proof. No blog, no audience, no course."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAYBOOK)


if __name__ == "__main__":
    main()
