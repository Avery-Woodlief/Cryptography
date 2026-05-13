def GCD(a, b):
	# computs greatest common divisor of a and b

	if (a < 0):
		return GCD(-1 * a, b)
	if (b < 0):
		return GCD(a, -1 * b)
	if (a > b):
		return GCD(b, a)
	if (a == 0):
		return b
	if (b == 0):
		return a

	return GCD(a, b % a)

def calcMod(g, a, m):

	if (GCD(g, m) == 1): # fermat's little theorem
		a %= (m-1)
	
	result = 1
	if (g > m):
		g %= m
	while (a > 0):
		if (a & 1 == 1): # if a is odd, update result
			result = (result * g) % m
		g = (g * g) % m # update g
		a >>= 1 # shift bits to the right by 1 (to satisfy while loop stop condition)
	return result


def pollard(N):

	'''
	INPUT: RSA integer N = pq (p, q are distinct primes hopefully both odd)
	OUTPUT: non-trivial factor of N
	'''

	#TODO: case where N is just a power of a single prime

	a0 = 2
	k = 1
	a = a0

	if (N % a == 0):
		print("N mod a is 0")
		return a

	while (GCD(a - 1 % N, N) == 1):
		k += 1
		a = calcMod(a, k, N)

		factor = GCD(a - 1 % N, N)

	return factor

pollard(11667324256881)
