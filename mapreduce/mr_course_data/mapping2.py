#!/usr/bin/env python3

import sys
import re

# score + city regex
pattern = r'^(\d+)\*\*\*CHINA_([A-Za-z]+)'

for line in sys.stdin:

    match = re.search(pattern, line)

    if match:

        score = match.group(1)
        city = match.group(2)

        # city    score
        print(f"{city}\t{score}")
