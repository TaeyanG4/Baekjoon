# [Bronze III] 주차 요금 정산하기 - 33753 

[문제 링크](https://acmicpc.net/problem/33753) 

### 성능 요약

메모리: 13728 KB, 시간: 31 ms, 언어: Python 3, 점수: 100점

### 분류

사칙연산, 수학

### 제출 일자

2026년 12월 02일 07:20:16

### 문제 설명

<p>진흥이는 한국정보기술진흥원의 주차장을 운영하고 있으며, 차량별로 요금을 자동으로 계산하는 주차 요금 정산 시스템을 개발하려고 합니다. 이때, 주차 요금은 다음과 같은 방식으로 부과됩니다.</p>

<ul>
<li>30분 이하로 주차한 경우 기본 요금 $A$원이 부과됩니다.</li>
<li>30분을 초과하여 주차한 경우, 기본 요금 $A$원에 더해 초과된 시간 $B$분마다 $C$원이 추가로 부과됩니다.</li>
<li>초과 시간이 $B$로 정확히 나누어떨어지지 않으면 올림하여 요금을 계산합니다.</li>
</ul>

<p>$A$, $B$, $C$와 차량의 주차 시간 $T$가 주어졌을 때, 해당 차량의 주차 요금을 출력하는 프로그램을 작성하세요.</p>

### 입력 

 <p>첫 번째 줄에 정수 $A$, $B$, $C$가 공백으로 구분되어 주어집니다.</p>

<p>두 번째 줄에 차량의 주차 시간을 의미하는 정수 $T$가 주어집니다.</p>

### 출력 

 <p>한 줄에 주어진 차량의 주차 요금을 출력하세요.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>7</td><td class="subtask-body"><p>$T \le 30$</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>21</td><td class="subtask-body"><p>$B = 1$</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>72</td><td class="subtask-body"><p>추가 제약 조건이 없습니다.</p>
</td></tr></tbody></table></div>

