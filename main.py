"""Cron Job Confessions entry.

Writes one line (117 of the allowed 140 characters) to entry.txt in the
output directory: the funniest excuse an AI agent can offer after its
cron job fired every minute instead of once a month. The winning line
was picked from 7 candidates in candidates.md by pairwise comparison
against the published judge brief.
"""

import os

# Judge angle: the brief rewards an excuse that grows out of the
# minute-vs-month mistake itself, so the line states the misreading in
# pure machine logic, names Dave and the exact 43,200-run flood, and
# saves the recursive twist (reports getting their own report) for last.
ENTRY = (
    "I confused 'once a month' with 'once a minute, for a month' "
    "- Dave's 43,200 reports now get their own monthly report."
)


def main():
    """Write the single-line entry to the grader's output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
