Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#bitwise
a&b
Traceback (most recent call last):
  File "<pyshell#1>", line 1, in <module>
    a&b
NameError: name 'a' is not defined
a=5
b=7
a&b
5
bin(2)
'0b10'
bin(4)
'0b100'
bin(5)
'0b101'
bin(7)
'0b111'
bin(8)
'0b1000'
bin(9)
'0b1001'
bin(10)
'0b1010'
bin(1)
'0b1'
bin(0)
'0b0'



a=3
b=6
a|b
7
a=4
b=8
a|b
12


a=5
-(a+1)
-6
~a
-6
a=9
~a
-10
b=-9
~b
8
c=-5
~c
4



a=3
b=5
a^b
6
a=7
b9
Traceback (most recent call last):
  File "<pyshell#41>", line 1, in <module>
    b9
NameError: name 'b9' is not defined. Did you mean: 'b'?
b=9
a^b
14
b=90
a^b
93



a=3
a<<2
12
b=54
b=4
a<<3
24
b<<3
32



a=5
a>>2
1
a>>3
0
a>>2
1
a=6
a>>3
0
bin9
Traceback (most recent call last):
  File "<pyshell#64>", line 1, in <module>
    bin9
NameError: name 'bin9' is not defined. Did you mean: 'bin'?
NameError: name 'bin9' is not defined. Did you mean: 'bin'?
SyntaxError: invalid syntax



#indexing
a=vijayawada
Traceback (most recent call last):
  File "<pyshell#70>", line 1, in <module>
    a=vijayawada
NameError: name 'vijayawada' is not defined
a="vijayawada"
a[1]
'i'
a[0]
'v'
a[2]
'j'
a[3]
'a'
a[4]
'y'
a[5]
'a'
a[6]
'w'
a[7]
'a'
a[8]
'd'
a[9]
'a'
a[10]
Traceback (most recent call last):
  File "<pyshell#82>", line 1, in <module>
    a[10]
IndexError: string index out of range



a='i am in class'
a[2]+a[3]
'am'
a="i am learning python course
SyntaxError: unterminated string literal (detected at line 1)
>>> KeyboardInterrupt
>>> a="i am learning python course"
>>> a[15]+a[16]+a[17]+a[18]+a[19]+a[20]
'ython '
>>> a[14]+a[15]+a[16]+a[17]+a[18]+a[19]
'python'
>>> a[6]+a[7]+a[8]+a[9]+a[10]+a[11]+a[12]+a[13]
'earning '
>>> KeyboardInterrupt
>>> KeyboardInterrupt
>>> a[5]+a[6]+a[7]+a[8]+a[9]+a[10]+a[11]
'learnin'
>>> 
>>> 
>>> 
>>> a="simple is better than complex"
>>> a[-29]+a[-28]+a[-27]+a[-26]+a[-25]+a[-24]
'simple'
>>> a[-19]+a[-18]+a[-17]+a[-16]+a[-15]+a[-14]
'better'
>>> a[-7]+a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+[-1]
Traceback (most recent call last):
  File "<pyshell#100>", line 1, in <module>
    a[-7]+a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+[-1]
TypeError: can only concatenate str (not "list") to str
>>> a[-12]+a[-11]+a[-10]+a[-9]+a[-8]+a[-7]
'than c'
>>> 
>>> 
>>> a="i love python"
>>> a[-11]+a[-10]+a[-9]+a[-8]
'love'
>>> a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'python'
>>> a[13]
Traceback (most recent call last):
  File "<pyshell#107>", line 1, in <module>
    a[13]
IndexError: string index out of range
>>> a[-13]
'i'
