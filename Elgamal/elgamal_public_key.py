from elgamal_private_key import elgamal_private_key

def CBM(g, n, A):
	'''
	CBM - Calculate Big Mod

	calculates g^n (mod A)
	'''
	a = g % A
	i = 1
	while (i < n):
		a *= g
		a %= A
		i += 1
	return a

def elgamal_public_key(pri):
	p, g, a = pri
	A = CBM(g, a, p)
	return (g, A, p)

	
