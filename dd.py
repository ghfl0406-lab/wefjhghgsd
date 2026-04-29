### 사칙연산
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    return a/b


a = 10
b = 5
op = "+"  #연산자 입력
if op == "+":
    print(a + b)
elif op == "-":
    print(a - b)
elif op == "*":
    print(a * b)
elif op == "/":
    print(a / b)
    elis:
    print("지원하지 않는 연산자입니다.")