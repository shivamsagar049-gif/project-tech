first = int(input('enter your first number : '))
operator = input('enter your operator : ')
second = int(input('enter your first number : '))

if operator == '+':
    print(first + second)

elif operator == '-':
    print(first - second)

elif operator == '*':
    print(first * second)

elif operator == '':
    print(first / second)
else:
    print('this is invalid operator')