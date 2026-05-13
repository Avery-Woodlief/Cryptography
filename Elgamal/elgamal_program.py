from elgamal_public_key import elgamal_public_key
from elgamal_private_key import elgamal_private_key
from elgamal_encipher import elgamal_encipher
from elgamal_decipher import elgamal_decipher

'''
while (True):

	msg = int(input("> "))
	pri = elgamal_private_key()
	pub = elgamal_public_key(pri)
	c1, c2 = elgamal_encipher(msg, pub)
	if (msg != elgamal_decipher((c1, c2), pri)):

		print("FAILED")
		print(f"msg: {msg}, pri: {pri}, pub: {pub}, (c1, c2): ({c1}, {c2})")


'''
f = open("file.txt", 'r')
o_encrypt = open("encrypted_output", 'w')
o_decrypt = open("decrypted_output", 'w')
public_keys = open("public_keys", 'w')
pri_keys = open("private_keys", 'w')

msg = f.read()
seq = []

for letter in msg:

	seq.append(ord(letter))

encrypted_out = []
private_keys = []

for m in seq:

	pri = elgamal_private_key()
	private_keys.append(pri)
	pub = elgamal_public_key(pri)
	public_keys.write(f"{pub}\n")
	pri_keys.write(f"{pri}\n")
	c1, c2 = elgamal_encipher(m, elgamal_public_key(pri))
	encrypted_out.append((c1, c2))

o_encrypt.write(f"{encrypted_out[0]}")
l = 0
for e in encrypted_out:

	l += 1
	if (l == 1):
		continue

	o_encrypt.write(f"\n{e}")

decrypted_out = []

i = 0
for p in private_keys:

	m = elgamal_decipher(encrypted_out[i], p)
	print(chr(m))
	o_decrypt.write(chr(m))
	decrypted_out.append(chr(m))
	i += 1


f.close()
o_encrypt.close()
o_decrypt.close()
public_keys.close()
pri_keys.close()
