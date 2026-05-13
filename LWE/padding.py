def is_power_of_two(n):
    return (n > 0 and (n & (n - 1)) == 0)

msg = ""

with open("binary_message.txt", "r") as f:
	for line in f:
		line_ = line[0:len(line)-1]
		msg = line_
		while (not is_power_of_two(len(msg))):
			msg += '0'
		print(msg)
