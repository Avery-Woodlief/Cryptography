from sympy import mod_inverse
import math

def CBM(g, n, A):
	'''
	CBM - Calculate Big Mod

	calculates g^n (mod A)
	'''
	if (n == 0):

		return 1

	a = g % A
	i = 1
	while (i < n):
		a *= g
		a %= A
		i += 1
	return a

def discrete_log(g, h, p):
	n = math.floor(math.sqrt(p-1)) + 1
	list1 = [CBM(g, n, p) for n in range(n)]
	list2 = [h*mod_inverse(g**(k*n), p) % p for k in range(n)]
	i = 0
	for elem in list1:
		j = list1.index(elem)
		try:
			i = list2.index(elem)
		except (ValueError):
			continue
		return j + i*n
	return None

print(discrete_log(74, 2167, 3119))
print(discrete_log(92, 229, 409))
print(discrete_log(3989, 4211, 4691))
print(discrete_log(301, 743, 937))
print(discrete_log(2383, 2383, 2557))
print(discrete_log(3000, 1429, 4253))
print(discrete_log(3178, 527, 6581))
print(discrete_log(68, 689, 2999))
print(discrete_log(3627, 4170, 5167))
