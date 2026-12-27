"""Feeds damaged versions of the reply to main.faults and lists the ones it lets through."""
import main

R = main.REPLY
BROKEN = {
    "empty": "",
    "no full stop": R[:-1],
    "two sentences": R.replace(", but", ". But"),
    "question": R[:-1] + "?",
    "line break": R.replace(", but", ",\nbut"),
    "double space": R.replace(" but", "  but"),
    "trailing space": R + " ",
    "curly quote": R.replace("'", "\u2019"),
    "wrong day": R.replace("New Year's Day", "Boxing Day"),
    "ending cut": R.replace(" until you hear how alone you are", ""),
    "ending first": "Hear how alone you are, " + R,
    "phone gone": R.replace("call my desk phone and ", ""),
    "stutter": R.replace("let it", "let let it"),
    "twice": R[:-1] + ", " + R,
    "exclamation inside": R.replace("wait,", "wait!"),
    "link": R[:-1] + " at www.example.com.",
    "lower case start": R[0].lower() + R[1:],
}
slipped = [name for name, text in BROKEN.items() if not list(main.faults(text))]
print("intact line refused" if list(main.faults(R)) else "intact line accepted")
print(f"{len(BROKEN) - len(slipped)} of {len(BROKEN)} refused; let through: {slipped}")
