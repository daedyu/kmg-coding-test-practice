n = int(input())

tmp = n
result = 0
while True:
    if tmp < 10:
        tmp = tmp * 10 + tmp
        result += 1
    else:
        tmp = (tmp % 10) * 10 + ((((tmp % 100) // 10) + tmp % 10) % 10)
        result += 1

    if tmp == n:
        print(result)
        exit()