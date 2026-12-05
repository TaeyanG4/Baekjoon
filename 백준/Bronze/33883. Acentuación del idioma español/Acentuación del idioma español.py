## taeyang's template (1.0.8)
#################################
## my import lines
import sys
import math
# import copy
# import ast
# import re
# import time
# import json
# import pprint
# from collections import *
# from heapq import *
# from queue import PriorityQueue
# from itertools import *
# from statistics import *
# from datetime import *
# from bisect import *
# from fractions import Fraction
# from decimal import *
# getcontext().prec = 20
#################################

def solution(s):
    vowels_set = set("aeiou")
    vowel_positions = [idx + 1 for idx, ch in enumerate(s) if ch in vowels_set]
    last_char = s[-1]

    if last_char in vowels_set or last_char in ("n", "s"):
        return vowel_positions[-2] if len(vowel_positions) >= 2 else -1
    return vowel_positions[-1] if len(vowel_positions) >= 1 else -1

if __name__ == "__main__":
    input = sys.stdin.readline
    S = lambda: map(int, input().split())
    INF = float('inf')
    # MOD = 10**9 + 7
    # sys.setrecursionlimit(10**6)
    # direction = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    
    s = input().strip()
    print(solution(s))