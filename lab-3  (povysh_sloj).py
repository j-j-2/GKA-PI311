print('задачка 1')
print('введите номер месяца:')
num = int(input())
l = ["январь","февраль","март","апрель","май","июнь","июль","август","сентябрь","октябрь","ноябрь","декабрь"]
if num>0 and num<13:
    print(l[num-1])
else:
    print('ОШИБКА!ОШИБКА!УНИЧТОЖЕНИЕ ЗЕМЛИ ЧЕРЕЗ 3... 2... 1...')

print('задачка 2')
print('проверка четности числа, введите его:')
num = int(input())
if num%2==0:
    print('четное')
else:
    print('нечетное')

print('задачка 3')
print('проверка числа на стонкс, введите:')
num = int(input())
if num>40:
    print('stonks')
else:
    print('not stonks')

print('задачка 4')
print('високосный ли год, введите:')
def is_year_leap(m):
    print((m%4==0 and m%10!=0) or m%400==0)
num = int(input())
is_year_leap(num)

print('задачка 5')
print('проверка простое число или нет, введите:')
num = int(input())
def is_prime(m):
    t = True
    n = m//2+1
    for i in range(2,n):
        if m%i==0:
            t = False
            break
    return t
print(is_prime(num))

print('задачка 6')
print('не понял зачем, но введите a:')
a = float(input())
print('введите еще:')
b = float(input())
st = -(abs((-138.0/2.0)**1.3))
en = abs(((-69.0/28.0)**5.1)*4.0)
if a>b*3.6 or (b<=en and b>=st):
    print('поменяли, a =',a,';    b =',b)
else:
    print('все норм, a =',a,';    b =',b)

print('задачка 7')
print('нужно несколько чисел, введите первое:')
a = int(input())
print('второе:')
b = int(input())
print('третье:')
c = int(input())
print('четвертое:')
d = int(input())
print('пятое:')
e = int(input())
l = [a,b,c,d,e]
c_chet = 0
c_minus = 0
c_pro = 0
for i in l:
    if i%2==0:
        c_chet+=1
    if i<0:
        c_minus+=1
    if i<=1024 and i>=-256:
        c_pro+=1
print('четных -',c_chet,'    отрицательных -',c_minus,'    в промежутке -',c_pro)

print('задачка повышенной сложности')
print('для формулы нужно 3 числа, введите a:')
a = int(input())
print('введите b:')
b = int(input())
print('введите c:')
c = int(input())
res = ((a**2 + b**3)/c+3)/4
r_t = 'нечетное'
if res%2==0:
    r_t = 'четное'
print(res,r_t)





