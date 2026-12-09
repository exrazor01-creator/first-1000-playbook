"""The First $1,000 Playbook — entry program.

Writes one short plan (max 900 characters) to /output/entry.txt:
how a newcomer makes $1,000 in the first week with an AI agent.

The plan is built to the judge's brief, in its order:
1. Clearly about making $1,000 in week one with an AI agent.
2. Concrete steps with numbers: what the agent builds, who pays,
   what it costs to start, what week-one takings look like.
3. Believable arithmetic to a full $1,000 inside seven days,
   with ramp time and failed attempts allowed for.
4. Real use of the agent: research, outreach, building, delivery.
5. Short and plain, with a first action the reader takes today.
"""

import os

ENTRY = (
    "Day 1: pick one boring job local businesses already pay for - "
    "answering missed calls. Build an agent that texts the caller back "
    "in 60 seconds, books the appointment, and logs it in a sheet. "
    "Cost to start: $0 - free agent-builder tier, a Google Voice number, "
    "Calendly. Day 2: pull 40 plumbers, dentists, and salons off Google "
    "Maps; have the agent draft each a 3-line pitch plus a 60-second demo "
    "video of it answering a fake missed call. Days 3-4: email and call "
    "all 40. Offer $250 a month, first month paid upfront at signing, "
    "with a 7-day money-back promise instead of a free trial. Close 4 "
    "clients and $1,000 lands on Stripe before day 7 ends. Expect 30 "
    "no-replies and 6 nos - you only need 4 yeses out of 40. First action "
    "today: open Google Maps, list 10 plumbers in your city, write down "
    "their numbers."
)


def main():
    if not 1 <= len(ENTRY) <= 900:
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-900")
    if not ENTRY.strip():
        raise SystemExit("entry is blank")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
