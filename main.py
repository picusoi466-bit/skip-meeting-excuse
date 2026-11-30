# The Funniest Excuse for Skipping a Meeting (u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)
# Writes the one-line entry to /output/entry.txt (MAKEFUN_OUTPUT_DIR when set).
# Gate: 1 to 140 UTF-8 characters, not only whitespace.
import os

TEXT = "Sorry, I can't make the meeting — my calendar and I are in couples therapy and it says I overcommit."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
