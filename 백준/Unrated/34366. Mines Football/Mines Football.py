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
    
    m = int(input())
    max_game = -INF
    min_game = INF
    max_month = -INF
    min_month = INF

    for _ in range(m):
        scores = list(S())[1:]
        max_game = max(max_game, max(scores))
        min_game = min(min_game, min(scores))
        total = sum(scores)
        max_month = max(max_month, total)
        min_month = min(min_month, total)

    print(max_game)
    print(min_game)
    print(max_month)
    print(min_month)