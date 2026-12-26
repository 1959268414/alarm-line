#!/usr/bin/env python3
"""A half-asleep line addressed to an alarm clock."""

import os

# six o'clock rings, and five more minutes always wins
# the half-asleep bargain I strike with my alarm clock
line = "You ring at six; I bargain for five more minutes. We both know I'm lying, but it's a beautiful one."
# this is where the finished line lands on disk
out_dir = "/output"
# make the place this line gets written to
os.makedirs(out_dir, exist_ok=True)
# entry.txt is the file the line goes in
path = os.path.join(out_dir, "entry.txt")
# the line is written here, then the file closes
with open(path, "w", encoding="utf-8") as f:
    f.write(line)
    f.write("\n")
print(line)
