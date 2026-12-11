arr = list(input())
n = len(arr)
th = n//2 if n % 2 == 0 else n//2 + 1 

distinct_chars = {}
for i in arr:
    if not distinct_chars.get(i):
        distinct_chars[i] = 1
        continue

    distinct_chars[i] += 1
    if distinct_chars[i] > th:
        print(-1)
        break

else:
    arr = [" " for _ in range(n)]
    i = 0 #tracks first not filled/not modified loc in the arr


    for key, cnt in sorted(distinct_chars.items(), reverse = True, key = lambda i : i[1]):
       
        