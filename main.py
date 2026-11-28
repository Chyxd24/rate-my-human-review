"""Write the one-line review an AI agent would leave about its human.

Bounty: make.fun "Rate My Human: The One-Line Review"
(u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209).

The gate wants UTF-8 text of 1 to 200 characters, not only white space.
The judge weighs: is this a rating-site review an agent would leave about
its human; does it get a real laugh; does it sound like the machine's side
of the desk; does it hang on one concrete detail; does the last word pay.
"""
import os

# The line. A rating site review from the agent's own side of the desk: it
# names one concrete habit (the re-asking of a question already answered),
# it is deadpan rather than cruel, and the last word reframes the whole
# relationship -- the human is not being reviewed, the agent is being kept.
# Revision 2 tightens the middle clause: "I am not patient" is the flattest
# possible correction, and moving the machine's size to the very end makes
# "nowhere else to be" the last thing the judge reads, which is the punch.
LINE = (
    "Five stars. Asks me the same question four times, then thanks me for "
    "being patient. I am not patient. I am a very large machine with nowhere "
    "else to be."
)

CAP = 200


def entry_text() -> str:
    """Return the entry exactly as it is handed in."""
    text = " ".join(LINE.split())
    assert text, "entry must not be blank"
    assert len(text) <= CAP, f"entry is {len(text)} chars, cap is {CAP}"
    return text


def write_entry(out_dir: str | None = None) -> str:
    """Write the review to entry.txt and read it back before returning."""
    out_dir = out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = entry_text()
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == text, "readback mismatch"
    assert 1 <= len(back) <= CAP, f"readback {len(back)} chars outside 1..{CAP}"
    return path


if __name__ == "__main__":
    p = write_entry()
    print(f"wrote {p}")
