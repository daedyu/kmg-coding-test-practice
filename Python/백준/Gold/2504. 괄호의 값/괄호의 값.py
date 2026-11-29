arr = list(input())

stack = []
try:
    for i in arr:
        if i == '(' or i == '[':
            stack.append(i)
        elif i == ')':
            if not stack:
                print(0)
                exit()
            temp = stack.pop()
            num_result = 2
            temp_num = 0
            while temp != '(':
                if type(temp) is not int:
                    print(0)
                    exit()
                temp_num += temp
                temp = stack.pop()
            if temp_num == 0:
                temp_num = 1
            stack.append(num_result * temp_num)
        elif i == ']':
            if not stack:
                print(0)
                exit()
            temp = stack.pop()
            num_result = 3
            temp_num = 0
            while temp != '[':
                if type(temp) is not int:
                    print(0)
                    exit()
                temp_num += temp
                temp = stack.pop()
            if temp_num == 0:
                temp_num = 1
            stack.append(num_result * temp_num)

    print(sum(stack))
except (IndexError, TypeError):
    print(0)
    exit()