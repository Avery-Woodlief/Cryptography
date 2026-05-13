# In file: any_directory/my_script.py
import sys, os
# Get the directory of the current script
current_dir = os.path.dirname(os.path.abspath(__file__))
# Get the parent directory
parent_dir = os.path.dirname(current_dir)
# Add the parent directory to sys.path
sys.path.insert(0, parent_dir)
# Now you can import modules from the parent directory
#from calculator_funcs import modular_inverse
from elgamal_public_key import CBM
from sympy import mod_inverse

def elgamal_decipher(enc, pri):

	c1, c2 = enc
	p, _, a = pri

	#print(f"{c1**a}, {CBM(c1**a, p-2, p) * (c1**a) % p}, {p}")

	#m = CBM(c1**a, p-2, p) % p
	#m *= c2

	m = (mod_inverse(c1**a, p) * c2) % p
	
	return m
