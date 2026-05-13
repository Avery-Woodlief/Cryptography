binary_v = ""

with open("original_message.txt", "r") as f:
	for line in f:
		line_ = line[0:len(line)-1]
		for l in line_:
			binary_v += str(ord(l))


print(bin(int(binary_v))[2:])
