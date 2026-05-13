from sympy.ntheory import discrete_log
from sympy import mod_inverse

public_keys = open("public_keys", 'r')
encrypted_output = open("encrypted_output", 'r')

hacked_message = open("hacked_message", 'w')

private_keys = []
primes = []

for line in public_keys:

	values = line.replace('(', '')
	values = values.replace(')', '')
	values = values[0:-1].split(',')
	g, A, p = (int(x) for x in values)

	a = discrete_log(p, A, g)
	private_keys.append(a)
	primes.append(p)

i = 0

for line in encrypted_output:

	values = line.replace('(', '')
	values = values.replace(')', '')
	values = values[0:-1].split(',')
	c1, c2 = (int(x) for x in values)

	a = private_keys[i]

	if (a == None):
		continue

	m = (mod_inverse(c1**a, primes[i])*c2) % primes[i]
	hacked_message.write(chr(m))
	i += 1
	
	
	

encrypted_output.close()
public_keys.close()
