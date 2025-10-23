print('задачка 1')
a = 5
b = int(input()) #нужен int!!
print(a*b)

print('задачка 2')
print('введите a')
a = int(input())
print('введите b')
b = int(input())
print((a+b)**2)

print('задачка 3') 
a = 15
b = 10
print('введите c')
c = int(input())
print((a+b)/c)

print('задачка 4')
a = int(input())
print('введите b')
b = int(input())
print((a+b)**2)

print('задачка 5')
print('введите a')
a = int(input())
print('введите b')
b = int(input())
print('введите c')
c = int(input())
pr = a+b+c
p = pr/2
s = (p*(p-a)(p-b)(p-c))**0.5
print('периметр =', pr, 'площадь =', s)

print('задачка 6')
a = int(input())
print('введите b')
b = int(input())
print(((a**3 + 14)/5)*b)

print('задачка 7')
a = int(input())
print('введите n')
n = int(input())
print('квадр числа =', a**2, 'потом =', (a**2)//n)



print('задачка 8') #задачка 8

print('для пункта 1: введите 2 дробных числа')
print('число 1')
a = float(input())
print('число 2')
b = float(input())
print('на какое число делить (разрешаю дробное)')
c = float(input())
print(int(a//c), int(b//c))

print('для пункта 2: введите два натуральных числа')
print('число 1')
b = int(input())
print('число 2')
b = int(input())
print(a*b)

print('для пункта 3: введите два натуральных числа')
print('число 1')
b = int(input())
print('число 2')
b = int(input())
print('на что делить')
c = int(input())
print(a/c-a//c, b/c-b//c)

#повыш слож
print('задачка 1')
print('введите секунды')
n = int(input())
mn = n//60 
ch = mn//60
dn = ch//24
print('дней', dn, 'часов', ch, 'минут', mn)

print('задачка 2')
print('введите n')
n = str(input())
nn = n*2
nnn = n*3
print(int(n)+int(nn)+int(nnn))
