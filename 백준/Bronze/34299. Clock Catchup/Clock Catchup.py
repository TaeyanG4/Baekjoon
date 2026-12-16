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

def to_seconds(time_str):
    h, m, s = map(int, time_str.split(":"))
    return h * 3600 + m * 60 + s

def solution(start, end):
    t1 = to_seconds(start)
    t2 = to_seconds(end)
    
    hours = t2 // 43200 - t1 // 43200
    minutes = t2 // 3600 - t1 // 3600
    seconds = t2 // 60 - t1 // 60
    return hours, minutes, seconds

if __name__ == "__main__":
    input = sys.stdin.readline
    S = lambda: map(int, input().split())
    INF = float('inf')
    # MOD = 10**9 + 7
    # sys.setrecursionlimit(10**6)
    # direction = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    
    start = input().strip()
    end = input().strip()
    print(*solution(start, end))