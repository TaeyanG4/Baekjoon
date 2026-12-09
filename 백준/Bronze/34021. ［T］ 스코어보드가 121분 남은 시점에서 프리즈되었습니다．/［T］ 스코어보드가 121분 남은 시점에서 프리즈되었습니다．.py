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

def solution(m, l, arr):
    freeze_time = m - l
    for s in arr:
        if s != -1 and s < freeze_time:
            freeze_time = s
    x = m - freeze_time
    unit = "minute" if x == 1 else "minutes"
    return f"The scoreboard has been frozen with {x} {unit} remaining."

if __name__ == "__main__":
    input = sys.stdin.readline
    S = lambda: map(int, input().split())
    INF = float('inf')
    # MOD = 10**9 + 7
    # sys.setrecursionlimit(10**6)
    # direction = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    
    t = int(input())
    for _ in range(t):
        n, m, l = S()
        arr = list(S())
        print(solution(m, l, arr))