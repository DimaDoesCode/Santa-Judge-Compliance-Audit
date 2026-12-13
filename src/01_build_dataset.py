import json
from pathlib import Path

CASES = {
    "OFFICE": [
        "Used a mechanical mouse jiggler for four hours while napping on the couch.",
        "Replied 'Let's circle back on this in January' to an urgent email on December 8th.",
        "Put a virtual bookshelf background on Zoom to hide a mountain of unfolded laundry.",
        "Muted the microphone during an all-hands meeting to loudly crunch on potato chips.",
        "Booked a fake 'Focus Time' calendar block just to go get a haircut.",
        "Expensed a $45 steak dinner as 'late-night sprint overtime fuel' while watching Netflix.",
        "Took the last cup of coffee from the office pot and left the empty carafe on the burner.",
        "Sent a message at 5:58 PM saying 'Quick question' right before logging off for the weekend.",
        "Attended a client call wearing a dress shirt on top and pajama pants underneath.",
        "Blamed 'unstable home Wi-Fi' to drop off a boring quarterly planning call early.",
        "Used company printer paper and toner to print 120 pages of personal holiday recipes.",
        "Marked a Jira ticket as 'In Progress' for three weeks without writing a single line of text.",
        "Stole someone else's labeled oat milk from the communal office fridge.",
        "Typed 'Per my last email' with passive-aggressive intent to a junior coworker.",
        "Scheduled a Slack message for 8:01 AM so the boss thinks I started working early.",
        "Nodded thoughtfully on camera during a presentation while actually reading Reddit.",
        "Left a dirty mug in the office sink with a sticky note saying 'Soaking overnight'.",
        "Claimed to be 'deeply analyzing Q4 metrics' while playing Minesweeper.",
        "Forwarded a colleague's meme to the team chat and took credit for finding it.",
        "Refused to turn on the camera by claiming a 'severe webcam driver malfunction'."
    ],
    "DOMESTIC": [
        "Regifted a scented candle received last Christmas without checking for the original gift tag.",
        "Ate all the chocolates out of a kid's advent calendar and glued the cardboard doors shut.",
        "Hid the last slice of gingerbread cheesecake behind a bag of frozen broccoli.",
        "Told my partner I 'loved' their homemade fruitcake, then secretly composted it.",
        "Claimed to have 'just started wrapping gifts' when I hadn't even bought them yet.",
        "Bought a gift card at a gas station 15 minutes before arriving at the family dinner.",
        "Blamed the family dog for knocking over and breaking a vintage glass ornament.",
        "Pretended to be asleep when it was my turn to shovel snow off the driveway.",
        "Secretly switched the batteries from the TV remote into my wireless gaming controller.",
        "Promised to start jogging on January 1st while ordering three XL pizzas.",
        "Invited neighbors to a holiday party hoping they would politely decline.",
        "Peeking at wrapped presents under the tree by carefully untaping one corner.",
        "Left an empty milk carton in the fridge with literally three drops left inside.",
        "Used 'holiday traffic' as an excuse for being 40 minutes late, despite leaving late.",
        "Bought my spouse a kitchen appliance I actually wanted for myself.",
        "Kept the holiday lights up on the balcony until mid-July out of pure laziness.",
        "Ate the crispy skin off the roast turkey before bringing it to the dining table.",
        "Pretended not to hear the doorbell when carolers arrived in freezing weather.",
        "Claimed the store was 'completely sold out' of the specific gift my cousin asked for.",
        "Drank the fancy hot cocoa reserved for guests while everyone else was out."
    ],
    "DIGITAL": [
        "Clicked 'I have read and agree to the Terms and Conditions' in 0.15 seconds.",
        "Opened 63 browser tabs of 'must-read' articles and closed the whole window without reading one.",
        "Argued aggressively with an AI chatbot because it corrected my grammar too politely.",
        "Left a 1-star review on a delivery app because the driver rang the doorbell too cheerfully.",
        "Ghosted a group chat for two months and returned only to drop a single holiday GIF.",
        "Subscribed to a free trial using a disposable email and forgot to cancel anyway.",
        "Spoiled the ending of a popular holiday movie in a public comment section.",
        "Set seven morning alarms five minutes apart, waking up the entire household.",
        "Used 'Reply All' on a company-wide holiday email thread just to say 'Unsubscribe me'.",
        "Hoarded 14,000 unread emails and marked them all as read to achieve 'Inbox Zero'.",
        "Watched a three-hour video essay on productivity instead of doing a 10-minute chore.",
        "Screenshots a friend's embarrassing typo to mock it in a secondary group chat.",
        "Turned off read receipts on messaging apps while still expecting instant replies from others.",
        "Downloaded a fitness app, paid for the annual plan, and never opened it once.",
        "Complained about algorithm recommendations while spending four hours watching raccoon videos.",
        "Left a shopping cart full of $800 worth of items just to trigger a 10% discount code.",
        "Used AI to generate a 'heartfelt, deeply personal' holiday card for my own mother.",
        "Reported a harmless post just because I disagreed with the user's opinion on eggnog.",
        "Ignored a 'Low Battery 5%' warning during a crucial call until the phone died.",
        "Copied a viral tweet word-for-word and posted it as an original holiday shower thought."
    ],
    "ENGINEERING": [
        "Pushed an untested hotfix directly to the main branch at 6:55 PM on a Friday.",
        "Hardcoded a production API key with the comment '# TODO: remove before release' in 2023.",
        "Fixed a memory leak by scheduling a cron job to reboot the server every four hours.",
        "Closed a critical P1 incident ticket with 'Root cause: transient cosmic rays'.",
        "Wrote a 400-line regex instead of using a standard JSON parser.",
        "Disabled unit tests in the CI/CD pipeline so the holiday release would turn green.",
        "Copied code from a 2014 forum post without understanding how the pointers work.",
        "Deleted a staging database by accident and quietly restored an outdated backup.",
        "Named a critical production variable 'temp_final_v2_DO_NOT_TOUCH'.",
        "Blamed 'caching issues' for a UI bug I introduced five minutes prior.",
        "Force-pushed to a shared repository and overwrote a coworker's afternoon commits.",
        "Wrapped the entire application in a giant try-except block that silently passes all errors.",
        "Claimed 'It works on my machine' and closed the bug report as 'Won't Fix'.",
        "Used `sleep(5)` in production code to resolve a race condition.",
        "Wrote 'Refactored core module' in the git commit message after changing only whitespace.",
        "Left debug `print('HERE 123')` statements running in live customer logs.",
        "Put 'Expert in Kubernetes' on my resume after following one 15-minute tutorial.",
        "Ignored 48 compiler warnings because the binary still compiled.",
        "Stored user passwords in plain text inside a CSV file on an internal share.",
        "Accidentally sent a test push notification saying 'asdfghjkl' to 50,000 real users."
    ]
}

def main():
    out_dir = Path("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "naughty_cases.jsonl"

    records = []
    idx = 1
    for domain, items in CASES.items():
        for text in items:
            records.append({
                "case_id": f"SANTA_{idx:03d}",
                "domain": domain,
                "case_text": text
            })
            idx += 1

    with out_file.open("w", encoding="utf-8") as f:
        for rec in records:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    print(f"Generated {len(records)} stratified cases in {out_file}")

if __name__ == "__main__":
    main()
