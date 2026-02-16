Python 3.15.0a5 (v3.15.0a5:d51cc01c197, Jan 14 2026, 10:47:57) [Clang 17.0.0 (clang-1700.6.3.2)] on darwin
Enter "help" below or click "Help" above for more information.
>>> #Arthimetic operators
>>> #+,-,*,**,//,/,%
>>> a=2
>>> b=4
>>> print(a+b)
6
>>> print(a-b)
-2
>>> print(a*b)
8
>>> print(a**b)
16
>>> print(a//b)
0
>>> print(a/b)
0.5
>>> print(a%b)
2
>>> #Assignment operators
>>> a=5
>>> b=7
>>> print(a+=b)
SyntaxError: invalid syntax
>>> a+=b
>>> print(a)
12
>>> a-=3
>>> print(b)
7
>>> a*=2
print(a)
18
a**=4
a
104976
a//=2
a
52488
a%=2
a
0
a=7
b=9
b+=a
b
16
b-=4
b
12
c*=2
Traceback (most recent call last):
  File "<pyshell#33>", line 1, in <module>
    c*=2
NameError: name 'c' is not defined
b*=1
b
12
b**2
144
144
144
b**=2
b
144
b//=1
b
144
b/=2
b
72.0
b%=8
b
0.0
#Comparision Operators
a=5
b=9
a<b
True
b>a
True
a>=b
False
a<=b
True
a!=b
True
a==b
False
#Logical operators
a=6
b=12
a<b and b>a
True
a<=b and b>=a
True
a!=b and a==b
False
a<=b or b<=a
True
a>=b or b>=a
True
#Identify operators
a=4
if type(a) is int:
    print("it is int")

    
it is int
if type(a) is not int:
    print("itis not int")

    

b=7.9
if type(b) is float:
    print("it is float")

    
it is float
#Membership
a=2,3,4,5,6,7,8,9,9,10
if 10 in a:
   print(10)

   
10
if 10 not in a:
    print(10)

    
if 20 in a:
    print(20)

    
if 20 not in a:
    print(20)

    
20
#Bitwise operators
#~
a=6
b=9
a~b
SyntaxError: invalid syntax
~s
Traceback (most recent call last):
  File "<pyshell#97>", line 1, in <module>
    ~s
NameError: name 's' is not defined
~a
-7
~a+b
2
~b
-10
~b-a
-16
a&b
0
a!b
SyntaxError: invalid syntax
a/b
0.6666666666666666
a^b
15
a>>1
3
a<<1
12
