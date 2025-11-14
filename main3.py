def add(P,Q):
    return P + Q
def sub(P,Q):
    return P - Q
def mul(P,Q):
    return P * Q
def div(P,Q):
    return P / Q
print('hello! this is a calculator  ')
print('select the operation you want to use ')
print('a. ADD')
print('b. SUBTRACT')
print('c. MULTIPLY')
print('d. DIVIDE')

choice = input('enter your choice(option a or b or c or d)  ')

num1 = int(input('enter the first number  '))
num2 = int(input('enter the second number  '))

if choice == 'a':
    print(num1 ," + ",num2,' = ', add(num1,num2))
elif choice == 'b':
    print(num1 ," - ",num2,' = ', sub(num1,num2))
elif choice == 'c':
    print(num1 ," * ",num2,' = ', mul(num1,num2))
elif choice == 'd':
    print(num1 ," / ",num2,' = ', div(num1,num2))
else:
    print('invalid input')