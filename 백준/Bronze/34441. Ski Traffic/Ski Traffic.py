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

def solution():
    pass

if __name__ == "__main__":
    input = sys.stdin.readline
    S = lambda: map(int, input().split())
    INF = float('inf')
    # MOD = 10**9 + 7
    # sys.setrecursionlimit(10**6)
    # direction = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    
    _ = input()
    h, m = map(int, input().strip().split(":"))
    day = input().strip()
    weather = int(input())
    snow = int(input())
    holiday = int(input())

    total = h * 60 + m
    if day in ("sat", "sun"):
        total *= 2
    if weather == 1:
        total *= 2
    if snow == 1:
        total *= 3
    if holiday == 1:
        total *= 3

    out_h, out_m = divmod(total, 60)
    print(f"{out_h}:{out_m:02d}")