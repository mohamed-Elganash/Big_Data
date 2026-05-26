#!/usr/bin/env python3

import sys
import re

word_pattern = re.compile(r"[A-Za-z]+")

write = sys.stdout.write

for line in sys.stdin:
    for word in word_pattern.findall(line):
        write(f"{word.lower()}\t1\n")
