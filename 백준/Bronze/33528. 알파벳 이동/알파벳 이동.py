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
    results = []
    for k in range(26):
        decoded = "".join(
            chr((ord(ch) - 65 - k) % 26 + 65) if "A" <= ch <= "Z" else ch
            for ch in s
        )
        results.append(decoded)
    return "\n".join(results)

if __name__ == "__main__":
    input = sys.stdin.readline
    S = lambda: map(int, input().split())
    INF = float('inf')
    # MOD = 10**9 + 7
    # sys.setrecursionlimit(10**6)
    # direction = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    
    s = input().rstrip("\n")
    print(solution(s))