import numpy as np
from math import pi as PI
from math import log as LOG
from math import e as eulerN
from math import ceil
import random

rng = np.random.default_rng()

'''
notation

n rows
m columns

If A is a matrix (n by m), then A[0][1] refers to entry of A on the first row and second column
'''

'''
NOTE: 
	the values for the variables s, messageBit are used for testing purposes
'''


def errEntries(n, q):
	'''
	n := # of rows
		pulled from the # of rows of A
	q := modulus
	'''


	alpha = random.random()
	while (alpha == 0.0): # ensures alhpa is in (0.0, 1.0) instead of [0.0, 1.0)
		alpha = random.random()

	sigma = 1.0#(alpha * q)/((2*PI)**(0.5))
	return np.round(np.random.normal(0, sigma, n)).astype(int)

q_ = 487
n_ = 20
m_ = ceil(n_*LOG(q_))


s = rng.integers(0, q_, m_) # Alice's secret

def publicKey(n, m, q):
	'''
	n := # of rows of A
	m := # of columns of A
	q := modulus
	S := custom or randomly chosen s
	'''

	if (m < n*LOG(q, eulerN)):
		print(f"BAD INPUT: m too small")
		return
	if (q <= 0):
		print(f"BAD INPUT: q too small")
		return

	e = errEntries(n, q)

	A = rng.integers(0, q, (n, m))

	b = ((A @ s) + e) % q

	return (A, b)




'''
Bob sends message to Alice
Alice computes A, b with secret s then shares (A, b)
Bob encrypts his message bit and sends cipher (u, v) to Alice
Alice decrypts
'''

A, b = publicKey(n_, m_, q_)

def cipherText(n, m, q, messageBit):

	r = rng.integers(0, 2, n)
	u = (r @ A) % q
	v = ((r.transpose() @ b) + messageBit * (q//2)) % q

	return (u, v)


def decrypt(u, v, q):

	val = (v - (u @ s)) % q

	if (val < q/4 or val > 3*q/4):
		return 0
	else:
		return 1


# TODO: pull messageBits from somwhere secure

nBits = 2**19
messageBits = [random.randint(0, 1) for i in range(nBits)]
#print(f"{messageBits} is original message")


#print(messageBits)

decodedMsg = []
encryptedMsg = []
for msgB in messageBits:
	u_, v_ = cipherText(n_, m_, q_, msgB)
	encryptedMsg.append((u_, v_))

	decodedMsg.append(decrypt(u_, v_, q_))

#print(f"{encryptedMsg} is the encryption")
#print(f"{decodedMsg} is after decryption")

if (decodedMsg == messageBits):
	print("success")
else:
	print("failure")

