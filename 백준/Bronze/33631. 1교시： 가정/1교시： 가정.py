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

def solution(stock, need, queries):
    cookies = 0
    results = []
    
    for q_type, val in queries:
        if q_type == 1:
            if all(stock[idx] >= need[idx] * val for idx in range(4)):
                for idx in range(4):
                    stock[idx] -= need[idx] * val
                cookies += val
                results.append(str(cookies))
            else:
                results.append("Hello, siumii")
        else:
            idx = q_type - 2
            stock[idx] += val
            results.append(str(stock[idx]))
            
    return "\n".join(results)

if __name__ == "__main__":
    input = sys.stdin.readline
    S = lambda: map(int, input().split())
    INF = float('inf')
    # MOD = 10**9 + 7
    # sys.setrecursionlimit(10**6)
    # direction = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    
    stock = list(S())
    need = list(S())
    q = int(input())
    queries = [tuple(S()) for _ in range(q)]
    print(solution(stock, need, queries))