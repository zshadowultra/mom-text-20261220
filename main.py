"""Write one mom-text entry exactly as it should reach the reader.

How this entry addresses the competition's five criteria:

1. Format: the entry itself is one message in Mom's voice.
   It has no narrator, speaker label, or surrounding quotation marks.
   Its 109 characters leave it within the 120-character limit.
2. Voice: Mom announces that she has discovered voice typing.
   The unpunctuated aside suggests she keeps recording while talking to Dad.
   Calling him Harold gives the accidental aside a specific addressee.
3. Comic turn: the affectionate opening sets up an ordinary family check-in.
   The bail-money request changes the meaning of that opening at the end.
   The $600 amount makes the family's predicament concrete.
4. Texting detail: the joke depends on dictation capturing unintended speech.
   Mom exposes the instructions that were supposed to shape her message.
   That connects the mistake directly to learning a phone feature.
5. Economy: the greeting supplies affection without an introductory scene.
   Asking whether her son is eating supplies a recognizable parental concern.
   The last words reveal why Harold is being coached to sound concerned.

These are design choices, not evidence of a win against the field.
The output preserves the wording so reviewers receive this exact version.
"""

from pathlib import Path

# The missing punctuation is part of the accidental voice-typing effect.
# Keep the greeting, aside, and final reveal together as a single message.
ENTRY = "Hi sweetheart I found voice typing no Harold ask if he's eating enough before you mention the $600 bail money"

# Check the actual message rather than the source-code line that contains it.
assert 1 <= len(ENTRY) <= 120

if __name__ == "__main__":
    # An absolute path gives the runner the same destination from any directory.
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    # Do not add a trailing newline to the submitted message.
    output.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"Wrote {len(ENTRY)}/120 characters to {output}")
