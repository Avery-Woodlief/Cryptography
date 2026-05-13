from random import randint
from elgamal_public_key import CBM

def elgamal_encipher(msg, pub):
	g, A, p = pub
	k = randint(1, 1000)
	c1 = CBM(g, k, p)
	c2 = msg * CBM(A, k, p)
	return (c1, c2)
