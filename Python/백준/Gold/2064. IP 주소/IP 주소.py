n = int(input())

arr = []

for _ in range(n):
    arr.append(list(map(int, input().split('.'))))

same_tmp = is_all_same = len(arr) <= 1 or all(x == arr[0] for x in arr)

if same_tmp:
    print('.'.join(map(str, arr[0])))
    print('255.255.255.255')
    exit()

for i in range(4):
    same = arr[0][i]
    for j in range(1, n):
        if same != arr[j][i]:

            for i2 in range(7, -1, -1):
                mask = 1 << i2
                comp = mask & arr[0][i]
                for j2 in range(1, n):
                    if mask & arr[j2][i] != comp:
                        val = 255 & (255 << mask.bit_length())
                        res = [255] * i + [val] + [0] * (3 - i)

                        ip_res = []

                        for o in range(i):
                            ip_res.append(arr[0][o])

                        ip_res.append(same & res[i])
                        ip_res += [0] * (3 - i)

                        print('.'.join(map(str, ip_res)))

                        print('.'.join(map(str, res)))
                        exit()