"""Write the First $1,000 Playbook entry text to /output/entry.txt."""

import os

TEXT = (
    "Sell auto repair shops a $289 missed-call text-back, paid upfront by Stripe link. "
    "A Twilio trial number texts the missed caller: 'Sorry we missed you. What car, and what is it doing?' "
    "Replies land in Google Sheets. One recovered brake job ($300+) pays your fee, so you sell payback, not software. "
    "TODAY ($0, 2 hrs): Maps search 'auto repair near me', list 40 shops (4.0+ stars, phone listed, a 1-star review saying 'never answered'). "
    "Agent drafts that text, a 60-second demo, and your Stripe link. "
    "Days 2-4: walk in 10am-2pm between jobs, play the demo, take $289 upfront. "
    "Math: 40 shops at 15% yes = 6 x $289 = $1,734 gross. Stripe takes $52; one refund (-$289) leaves $1,393 kept by day 7. "
    "Days 5-7: agent builds each flow (90 min) and QA sheet (10 min). "
    "If only 3 yes by day 4 (7.5%): list 40 more day 5, expect 3 more, still 6 yeses and about $1,393 kept. "
    "First move: run that Maps search now."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
