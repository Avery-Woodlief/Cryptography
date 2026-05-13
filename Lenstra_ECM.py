from random import randint
from sage.all import *
from math import gcd as GCD


def constructCurve(N):

	A = randint(0, N-1)
	a = randint(0, N-1)
	b = randint(0, N-1)
	
	B = (pow(b, 2, N) - pow(a, 3, N) - (A*a)) % N
	E = None
	try:
		E = EllipticCurve(Zmod(N), [A, B])
	except (ArithmeticError):
		return constructCurve(N)

	return (E, a, b)

def LECM(N):
	L = 200
	E, a, b = constructCurve(N)
	P = E((a, b))
	for J in range(2, L):		
		try:
			K = (J-1)*P
			Q = J*P
			P = Q
		except (ZeroDivisionError):
			x, y, z = K
			if (GCD(N, y) == 1):
				return LECM(N)
			else:
				return GCD(N, y)

	return LECM(N)

print(LECM(35000))
	
