from random import randint

def MW(N, k):
	if (N == 1):
		return 0
	if (N == 2):
		return 0

	if (N % 2 == 0):
		return 1
	elif (N % 3 == 0):
		return 1
	s = 0
	A = N
	while (A % 2 == 0):
		A >>= 1
		s += 1

	d = (N-1)//(2**s)

	for i in range(k):
		a = randint(2, N-1)
		x = pow(a, d, N)
		y = 1
		for j in range(s):
			y = pow(x, 2, N)
			if (y == 1 and (x not in (1, N-1))):
				return 1 # composite
			x = y
		if (y != 1):
			return 1
	return 0 # probably prime


limit = 1
primes = []

while (len(primes) < limit):
	candidate = randint(10000000000001000000000000000000000000000000000000000000000000, 10000000010000000000001000000000000000000000000000000000000000000000000000000000000000100000000000010000000000000000000000000000000000000000000000000000000000000)
	if (MW(candidate, 10000) == 0):
		primes.append(candidate)
		primes = list(set(primes))

print(primes)
