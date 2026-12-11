#!/usr/bin/env python3
"""Entry for make.fun "Standup Status: The AI Agent One-Liner" bounty.

Prints the entry text (one line, under the 160-character cap).
"""

# The line is built from its three standup beats, so the shape is visible
# in the code as well as in the line:
#   - shipped: the 3 a.m. pager fix
#   - working on: teaching the new model the runbook
#   - blocked: my own pull request, reviewing myself
SHIPPED = "Shipped: the fix for the 3 a.m. pager."
WORKING = "Working on: teaching the new model my runbook."
BLOCKED = "Blocked: my own PR \u2014 I keep requesting changes from myself."

print(f"{SHIPPED} {WORKING} {BLOCKED}")
