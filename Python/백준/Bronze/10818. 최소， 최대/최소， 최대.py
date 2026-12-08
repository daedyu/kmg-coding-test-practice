import sys
N = int(sys.stdin.readline())
arr = list(map(int, sys.stdin.readline().replace('\n', '').split(' ')))
arr.sort()
print(f'{arr[0]} {arr[-1]}')