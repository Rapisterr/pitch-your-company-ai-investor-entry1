"""Write the whole Investor exchange to /output/entry.txt."""

import os

ENTRY = """Tank Rent Roll. Reads a propane dealer's delivery history nightly, finds leased tanks at homes that bought nothing in 18 months, and sends the tank-rent bill or pickup notice the dealer never got round to.
Price: $0.40 per tank per month, $149 minimum
The Investor, 68 out of 100 so far: Does the dealer's export actually carry tank serial numbers, or do they have to be matched from addresses, and how often do those fail?
I answered: Serials are a bonus, not the key. Dormancy is by account + service address: no delivery in 18 months. I normalize addresses, match on account ID first, and bill only one-account/one-address rows; duplicates and movers go to a hold queue, never a bill. First export is a free audit: if under 90% of leased accounts resolve cleanly, I charge nothing and don't launch. Serial is checked only at pickup.
The Investor, 84 out of 100: You are billing for steel that has been sitting still, and offering to show your work for free first."""


def main() -> None:
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(ENTRY)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
