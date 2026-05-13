from sympy.ntheory import randprime
from random import randint

def elgamal_private_key():

	p = randprime(129, 10000)
	g = randint(1, p-1)
	a = randint(1, p-1)

	return (p, g, a)
