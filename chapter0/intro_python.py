#numbers
x = 3
y = 2.5
print(type(x))

#bool
t= True;f = False
print(not t)
print(t != f)

#string
h = 'hello'
w = 'world'
hw = h+ ' ' + w
print(hw)
print('%s %s %d'%(h , w , 12))

s = 'hello '
print(s.capitalize())
print(s.upper())
print(s.lower())
print(s.rjust(9))
print(s.center(8))
print(s.replace('ello' , 'ELLO'))
print('         hello '.strip())

# list
s = [1,2,3]
s.append(56)
print(s)
x = s.pop()
print(s , x)

# slicing
s = list(range(10))
print(s[5:8])
print(s[:6])
print(s[1:])
print(s[:-1])
print(s[::-1])

# loop
s = ['animal' , 'human' , 'heroes']
for i in s:
    print(i)

for idx , i in enumerate(s):
    print('%d : %s'%(idx+1 , i))

# list comprehension
s = list(range(10))
a = []
for x in s:
    a.append(x ** 2)
    print(a)

s = [1,2,3,4,5]
x = [a**2 for a in s]
print(x)
x = [a**2 for a in s if a%2 == 0]
print(x)

# dictionary
a = {'cat': 'cute' , 'dog': 'furry'}
print(a['cat'])
print('cat' in a)
a['fish'] = 'null'
print(a)
print(a.get('fish' , 'n/a'))
print(a.get('monkey' , 'n/a'))
del a['fish']


ft = {'human':2 , 'cat':4 , 'spider': 8}
# for n , m in ft.items():
#     print('%s : %d'%(n,m))

for i in ft:
    legs = ft[i]
    print('%s : %d'%(i , legs))

# dictionary comprehension
a = [1,2,3,4,5,6]
x = {w:w**2 for w in a if w % 2 == 0}
print(x)

# sets
s = {'dog' , 'cat', 'animal'}
print(type(s))
print('catt' in s)
s.add('cat')
s.add('mouse')
s.remove('animal')
print(len(s))

# set comprehension
from math import sqrt
a = {int(sqrt(x)) for x in range(10)}
print(a)


# tupples
a = {(x,x+1):x for x in range(10)}
print(a)
q = (10,2)
print(type(q))

# function
def signn(x):
    if x>0:
        return 'positive'
    elif x<0:
        return 'negative'
    else:
        return 'zero'

for a in range(-5,10):
    print(signn(a))



def hello(name:str , loud = False):
    if loud:
        print('%s %s'%('hello'.upper() , name.upper()))
    else:
        print('%s %s'%('hello' , name.lower()))

hello('Yasin')

# class
...