#!/usr/bin/env python3
"""UserPromptSubmit hook: a prompt that carries design-reference links gets one line of context
naming the moodboard skill.

In one product's work, about a dozen messages carried Pinterest and X links and the moodboard
skill ran for none of them: the links were read one at a time in a browser, no reference got a
job, and the art had no benchmark. A skill's description did not fire mid-task, so this does.

Reads the hook's JSON on stdin (the prompt is in "prompt"), prints the hook's JSON on stdout,
and prints nothing when the prompt has no such link. Standard library only.
"""
import json
import re
import sys

SITES = {
    "Pinterest": r"pin\.it/\w|pinterest\.[a-z.]+/pin/",
    "X": r"(?:x|twitter)\.com/\w+/status/\d",
    "Threads": r"threads\.(?:net|com)/",
    "Instagram": r"instagram\.com/(?:p|reel)/",
    "Dribbble": r"dribbble\.com/shots/",
    "Behance": r"behance\.net/gallery/",
}


def main():
    try:
        event = json.load(sys.stdin)
    except ValueError:
        return
    prompt = str(event.get("prompt") or event.get("user_prompt") or "")
    found = {site: len(re.findall(r"https?://(?:www\.|[a-z]{2}\.)?(?:" + pat + ")", prompt, re.I))
             for site, pat in SITES.items()}
    found = {site: n for site, n in found.items() if n}
    if not found:
        return
    total = sum(found.values())
    note = (f"This message carries {total} link{'s' if total > 1 else ''} to {', '.join(found)}. "
            "When they are design references (art, UI, icons, type, motion), run the moodboard skill's "
            "fetch and breakdown on all of them first, so each becomes a card with one job and the trend "
            "count sees the batch. A link shared for another reason is read as usual.")
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": note}}))


if __name__ == "__main__":
    main()
