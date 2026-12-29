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
    
    t = int(input())
    out = []
    for _ in range(t):
        n = int(input())
        k = 1
        p = 5
        while p < n:
            p *= 5
            k += 1
        if k == 1:
            out.append("MIT time")
        else:
            out.append(f"MIT^{k} time")
    sys.stdout.write("\n".join(out) + "\n")