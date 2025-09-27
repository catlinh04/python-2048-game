import random
from game import config


def weighted_choice():
    r = random.random()
    s = 0.0

    for v, w in config.RATE.items():
        s += w
        if r < s:
            return v
    return None