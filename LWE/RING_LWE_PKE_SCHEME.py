import numpy as np
np.set_printoptions(threshold=np.inf)
from math import pi as PI
from math import log as LOG
from math import e as eulerN
import random
from sympy import isprime as is_prime

rng = np.random.default_rng()

import sys
import os



sys.path.append(os.path.abspath(".."))

from math_functions import *


with open("padded_bin_msg.txt", "r") as f:
	for line in f:
		line_ = line[0:len(line)-1]
		msg = list(line_)

msg_ = []

for m in msg:
	msg_.append(int(m))

msg_ = np.array(msg_)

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


n_ = len(msg_)#2**15 # power of two

def find_prime_for_ntt(n, start_k=1):
    k = start_k
    while True:
        q = 2 * n * k + 1
        if is_prime(q):   # use your own primality test
            return q
        k += 1


q_ = find_prime_for_ntt(n_)#find_prime_q_numpy(n_)
#print(f"found modulus to be q = {q_}")

omega = primitive_nthRootUnity_ModPrime(n_, q_)
psi = find_L_from_primitive_root(omega, n_, q_)

#print(f"found psi, psi = {psi}")

#B = n_ * LOG(q_)
#s = repeatVectorPick(rng.integers, B, n_, q_)

s = rng.integers(0, q_, n_)
nw_s = negative_wrap(s, q_)

a = rng.integers(0, q_, n_)
nw_a = negative_wrap(a, q_)

#print(f"found s")

def publicKey(n, q):
	#B = n * LOG(q)
	# Alice picks secret key with the condition that it is 'short', that is, the secret's norm satisfies a fixed upperbound
	#s = repeatVectorPick(rng.integers, B, n, q)
	
	e = errEntries(n, q)
	#print(e)

	#nw_a = negative_wrap(a, q)
	#nw_s = negative_wrap(s, q)

	b = negacyclic_conv_ntt(nw_a, nw_s, psi, q) + e

	return (nw_a, negative_wrap(b, q))

a, b = publicKey(n_, q_)
#print(f"public key generated: {a}, {b}")
#print("public key generated")

def cipherText(n, q, msg):
	#B_error = 0.001
	# creating two VERY small errors
	#e1 = repeatVectorPick(errEntries, B_error, n, q)
	#e2 = repeatVectorPick(errEntries, B_error, n, q)

	#t = repeatVectorPick(rng.integers, B_error, n, q)
	t = rng.integers(0, q, n)

	nw_t = negative_wrap(t, q)
	#nw_a = negative_wrap(a, q)
	

	c1_ALT = negative_wrap(negacyclic_conv_ntt(nw_a, nw_t, psi, q), q)
	#print(negative_wrap(c1_ALT, q))
	c2_ALT = negative_wrap(negacyclic_conv_ntt(negative_wrap(negacyclic_conv_ntt(nw_a, nw_s, psi, q), q), nw_t, psi, q), q) + (msg* floor(q/2))

	return (np.array(c1_ALT), np.array(c2_ALT))
	


#msg_ = np.array(rng.integers(0, 2, n_))
#msg_ = np.array([0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 0, 1, 1])
#print(msg_)
#print(f"encrypting message of size {len(msg_)} bits...")

c1, c2 = cipherText(n_, q_, msg_)
print(f"PUBLIC KEY:\n\t{a}\n\t{b}")
print(f"CIPHERTEXT:\n\t{c1}\n\t{c2}")




print("decrypting message...")
v = (c2 - negacyclic_conv_ntt(c1, s, psi, q_)) % q_
recovered = np.round(v / (q_//2)) % 2
#recovered = (c2 + negacyclic_conv_ntt(-1 * c1, s, q_))
#print(recovered == msg_)


fail = False

for i, j in zip(recovered, msg_):
	if (i != j):
		print("failure\n")
		fail = True
		break
if (not fail):
	print("success: decrypted message is equivalent to original message before encryption\n")
