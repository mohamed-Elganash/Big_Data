#!/usr/bin/env python3

import sys

for line in sys.stdin:

    # remove spaces/newlines
    line = line.strip()

    # split words
    words = line.split()

    # print each word with count 1
    for word in words:

        print(f"{word}\t1")
