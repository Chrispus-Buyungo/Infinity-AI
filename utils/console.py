import sys
import time
import random

def typewriter(text, fast=False):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()

        if fast:
            time.sleep(0.005)
        else:
            if char in ".!?":
                time.sleep(0.3)
            else:
                time.sleep(random.uniform(0.01, 0.03))

    print()