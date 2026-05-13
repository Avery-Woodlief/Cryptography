from sympy import mod_inverse

def GCD(u, v):
	if (v == 0):
		return u
	else:
		return GCD(v, u % v)

def calcBigMod(g, a, m):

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

#p = 1039843751
#g = 7
#h = 581869302

#q = 5

#print(calcBigMod(h, 101, p))
'''
arrow = calcBigMod(g, (p-1)//q, p)
target = calcBigMod(h, (p-1)//(q**8), p)
divisor = calcBigMod(g**(4 + (0 * 5) + (1*(5**2)) + (2*(5**3)) + (0 * (5**4)) + (0 * (5**5)) + (3 * (5**6)) + (2 * (5**7))), (p-1)//(q**8), p)

target = (mod_inverse(divisor, p) * target) % p
#arrow = (mod_inverse(divisor, p) * arrow) % p
print(arrow)
print(target)

for i in range(q):
	if (calcBigMod(arrow, i, p) == target):
		print(i)
'''


#print(calcBigMod(g, 313484654, p))

p = 17

for i in range(1, p):
	print(calcBigMod(p - 1, i, p))
