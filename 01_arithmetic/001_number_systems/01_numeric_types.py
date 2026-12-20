# Numeric Types in Python 01_arithmetic/001_number_systems/01_numeric_types.py

a = 5
b = 5.0
c = -10
d = 0.25
e = 2 + 3j

print(type(a)) # <class 'int'>
print(type(b)) # <class 'float'>
print(type(c)) # <class 'int'>
print(type(d)) # <class 'float'>
print(type(e)) # <class 'complex'> 

number = 2 ** 100

print(number)
print(type(number))


a = int(3.99)
b = int(-3.99)
c = float(5)
d = int("42")
e = float("3.14")
f = str(100)

print(a)
print(b)
print(c)
print(d)
print(e)
print(f)

print(10 / 2)
print(10 // 2) # Floor division

print(type(10 / 2))
print(type(10 // 2))



# importing some stuff 

import math
from fractions import Fraction

natural = 5
integer = -7
rational = Fraction(1, 3)
irrational_approx = math.sqrt(2)
pi_approx = math.pi

print(natural)
print(integer)
print(rational)
print(irrational_approx)
print(pi_approx, "approximation of pi") 
# print(comp)


# more import statements
from math import pi, sqrt

print(pi)
print(sqrt(16))



# fractions (already imported) 

a = Fraction(1, 3)
b = Fraction(1, 6)

print(a, 'first fraction')
print(b, 'second fraction')

print(a + b)
print(a - b)
print(a * b)
print(a / b, 'division of fractions')






# endfile