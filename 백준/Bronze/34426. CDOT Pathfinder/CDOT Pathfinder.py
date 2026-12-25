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
    
    legs = int(input())
    for _ in range(legs):
        r = int(input())
        data = list(S())
        best_idx = 1
        best_v, best_d = data[0], data[1]
        for i in range(1, r):
            v, d = data[2 * i], data[2 * i + 1]
            if d * best_v < best_d * v:
                best_v, best_d = v, d
                best_idx = i + 1
        print(best_idx)