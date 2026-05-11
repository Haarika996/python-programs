Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
t1=(1,2,3)
t2=(4,5,6)
t1+t2
(1, 2, 3, 4, 5, 6)
t1*5
(1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3)
len(t1)
3
min(t1)
1
max(t1)
3
import math
import math.avg(t1)
SyntaxError: invalid syntax
sum(t1)
6
t=(25,78,65,88,97)
for i in range(len(t)):
    print(t[i])

    
25
78
65
88
97
for i in range(len(t)):
    print(i)

    
0
1
2
3
4
for ele in t:
    print(ele)

    
25
78
65
88
97
t.count(25)
1
t.index(65)
2
del t[2]
Traceback (most recent call last):
  File "<pyshell#22>", line 1, in <module>
    del t[2]
TypeError: 'tuple' object doesn't support item deletion
del t

t
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    t
NameError: name 't' is not defined. Did you mean: 't1'?
>>> t=(20)
>>> print(type(t))
<class 'int'>
>>> t=(1.2)
>>> print(type(t))
<class 'float'>
>>> t=(20,)
>>> print(type(t))
<class 'tuple'>
>>> s="python"
>>> s
'python'
>>> s="python programming"
>>> s
'python programming'
>>> s[1]
'y'
>>> s[-1]
'g'
>>> s[:]
'python programming'
>>> s[4:]
'on programming'
>>> s[:10]
'python pro'
>>> 
================== RESTART: C:/Users/USER/Documents/Haarika-python-programming/strings.py =================
python
      programming lab
