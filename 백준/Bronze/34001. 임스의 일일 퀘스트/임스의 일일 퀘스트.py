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

def calc(level, regions):
    res = []
    for req, r1, r2 in regions:
        if level < req:
            res.append(0)
        elif level >= r2:
            res.append(100)
        elif level >= r1:
            res.append(300)
        else:
            res.append(500)
    return res

def solution(level):
    arcane = [
        (200, 210, 220),
        (210, 220, 225),
        (220, 225, 230),
        (225, 230, 235),
        (230, 235, 245),
        (235, 245, 250),
    ]
    grandis = [
        (260, 265, 270),
        (265, 270, 275),
        (270, 275, 280),
        (275, 280, 285),
        (280, 285, 290),
        (285, 290, 295),
        (290, 295, 300),
    ]
    return calc(level, arcane), calc(level, grandis)

if __name__ == "__main__":
    input = sys.stdin.readline
    S = lambda: map(int, input().split())
    INF = float('inf')
    # MOD = 10**9 + 7
    # sys.setrecursionlimit(10**6)
    # direction = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    
    l = int(input())
    a_res, g_res = solution(l)
    print(*a_res)
    print(*g_res)