Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#arthematic
#+,-,*,//,/,**,%
a=5
b=2
print(a+b)
7
print(a-b)
3
printa*b)
SyntaxError: unmatched ')'
print(a*b)
10
print(a//b)
2
print(a/b)
2.5
print(a**b)
25
print(a%b)
1
#assigment
#assigment

a=5
b=7
a+=b

a
12
a
12
a-=b
a
5
a-=3
a
2
3
3
#assignment
a=5
b=7
print(a+=b)
SyntaxError: invalid syntax
a+=b
a
12
a
12
a-=3
a
9
#comparision
a=5
b=9
a<b
True
a>b
False
a<=b
True
a>=b
False
a!=b
True
a==b
False
#logical
a=6
b=12
a<b and b.a
Traceback (most recent call last):
  File "<pyshell#47>", line 1, in <module>
    a<b and b.a
AttributeError: 'int' object has no attribute 'a'
a<b and b>a
True
a<=b and b>=a
True
a!=b and a==b
False\
a<=b or b<=a
True
a>=b or b>=a
True
#identify
a=4
if type (a) is int:
    print("it is a int")

    
it is a int
if type (a) is not int:
    print("its not int")

...     
>>> 
>>> 
>>> 
>>> 
>>> 
>>> #membership
...     
>>> a=1,2,3,4,5,6,7,8
>>> if 5 in a:
... 
...     print{
...         
SyntaxError: '{' was never closed
>>> ptint(a)
Traceback (most recent call last):
  File "<pyshell#71>", line 1, in <module>
    ptint(a)
NameError: name 'ptint' is not defined. Did you mean: 'print'?
>>> 
>>> print(5)
5
>>> 
>>> if 10 not in a:
...    print(10)
... 
10
>>> #bitwise
>>> a=6
>>> b=8
>>> a&b
0
>>> a=3
>>> b=9
>>> a7b
Traceback (most recent call last):
  File "<pyshell#84>", line 1, in <module>
    a7b
NameError: name 'a7b' is not defined
>>> a&b
1
