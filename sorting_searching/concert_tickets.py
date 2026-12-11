import sys
from bisect import bisect
input=sys.stdin.readline
sys.setrecursionlimit(200000)

#application DJU data structure

def get_endpoint(idx):
	if idx==-1 or endpoints[idx]==idx:
		return idx
	endpoints[idx]=get_endpoint(endpoints[idx])
	return endpoints[idx]


n, m = map(int, input().split())
ticket_price = sorted(int(i) for i in input().split()) 
asked_price = [int(i) for i in input().split()] 
endpoints = list(range(n))
for i in asked_price:
	pos = get_endpoint(bisect(ticket_price, i) - 1)
	if pos >= 0:
		print(ticket_price[pos])
		endpoints[pos] = pos - 1
	else:
		print(-1)