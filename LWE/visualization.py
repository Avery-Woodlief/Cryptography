import numpy as np
import random
from math import ceil, floor
from math import log as LOG
from math import pi as PI
from math import sqrt
from math import e as EULER_N
from itertools import product
import matplotlib.pyplot as plt
import sympy as sp
from sage.all import GF, Matrix, vector
from gram_schmidt import *

rng = np.random.default_rng()



def highlight_yellow(text):
    return f" \033[30;43m{text}\033[0m"
def highlight_red(text):
    return f" \033[30;41m{text}\033[0m"
def highlight_green(text):
    return f"\033[30;42m{text}\033[0m"


def white_text(text):
    return f"\033[97m{text}\033[0m"



        

class GeomMixin:

    dist = lambda self,u,v: sqrt(sum([(u[i] - v[i])**2 for i in range(len(v))]))

    def points_collide_sphere(self, center, r, list_of_points):
        hits = []
        found = False
        for point in list_of_points:
            if (self.dist(center, point) < r):
                for h in hits:
                    if np.array_equal(point, h):
                        found = True
                if not found:
                    hits.append(point)
                else:
                    found = False

        return np.array(hits)
        

class MathMixin:

    norm = lambda self, v: sqrt(sum((v[i]**2 % self.q) for i in range(len(v))) % self.q)

    def centered_mod_diff(self, x, y):
        d = (x - y) % self.q
        return ((d + self.q//2) % self.q) - self.q//2

    def negative_wrap_val(self, val):
        return ((val + self.q//2) % self.q) - self.q//2

    def negative_wrap_point(self, point):
        transformed_point = []
        for p in point:
            transformed_point.append(self.negative_wrap_val(p))
        return np.array(transformed_point)


class GraphMixin:

    graph_lattice_points = lambda self: self.ax.scatter(np.array(self.x_vals), np.array(self.y_vals), np.array(self.z_vals), s=5)
    plot_single_point = lambda self, point, c="black", s_=20: self.ax.scatter(point[0], point[1], point[2], s=s_, color=c, marker="x")
    def plot_sphere(self, center, r):
        a = center[0]
        b = center[1]
        c = center[2]


        phi = np.linspace(0, np.pi, 50)
        theta = np.linspace(0, 2*np.pi, 50)

        phi, theta = np.meshgrid(phi, theta)

        x = a + r * np.sin(phi) * np.cos(theta)
        y = b + r * np.sin(phi) * np.sin(theta)
        z = c + r * np.cos(phi)

        self.ax.plot_surface(x, y, z, alpha=0.05, color="red")
        self.ax.set_box_aspect([1,1,1])

class LatticeBase(MathMixin, GeomMixin):

    def __init__(self, n, m, q, provided_basis):
        super().__init__()
        self.basis = provided_basis
        self.points=[]
        self.M = max(m, n)
        self.n = n
        self.q = q
        self.x_vals=[]
        self.y_vals=[]
        self.z_vals=[]

        self.fig = plt.figure()
        self.ax = self.fig.add_subplot(111, projection='3d')
        self.ax.grid(False)
        self.ax.axis("off")
        self.ax.set_xlabel("X")
        self.ax.set_ylabel("Y")
        self.ax.set_zlabel("Z")
        
  
        for coeffs in product(range(-self.M, self.M+1), repeat=n):
            lattice_point = sum(c*b for c, b in zip(coeffs, self.basis)) % self.q
            self.points.append(lattice_point)
            self.x_vals.append(lattice_point[0])
            self.y_vals.append(lattice_point[1])
            self.z_vals.append(lattice_point[2])
        #print(self.points)


    
def NearestInteger(x):
    return (floor(x + 0.5) + ceil((2*x - 1)/4) - floor((2*x - 1)/4) - 1)

class Attacker (LatticeBase, GraphMixin):

    def __init__(self, public_key):
        
        self.A = public_key[0]
        #print(self.A)
        self.b = public_key[1]
        #print(f"b = {self.b}")
        self.n = len(self.A)
        self.m = len(self.A[0])
        self.q = public_key[2]
        super().__init__(self.n, self.m, self.q, self.A.transpose())
        #print(EULER_N)
        #print(f"m, n = {self.m, self.n}")
        #self.lattice = LatticeBase(self.n, self.m, self.q, self.A.transpose())

       

    def operate(self):
        points = self.points

        distances = dict()
        for K in points:
            distances[f"{self.dist(K, self.b)}"] = K
        self.K = distances[f"{min(distances.keys())}"]
        
        print("Attacker found a value for K, sovling for secret...")
        print(f"\tAttacker K = {self.K}")
        self.e = self.b - self.K
        LHS = Matrix(GF(self.q), [list(a) for a in (self.A)])
        try:
            RHS = vector(GF(self.q), list(self.b - self.e))
        except(TypeError):
            print("fixing TypeError issue")
            RHS = vector(GF(self.q), list(self.b - self.e))
            fixed_RHS = [NearestInteger(rhs) % self.q for rhs in RHS]
            RHS = tuple(fixed_RHS)
            
        self.s = np.array(LHS.solve_right(RHS))
        print(f"\tAttacker 's' = {self.s}")
        try:
            print(f"\tAttacker 'b' = {((self.A @ self.s) + self.e) % self.q}")
            print(f"\tAttacker 'e' = {self.e}")
        except(TypeError):
            print("what is here...?")
            print(self.e)
        print(f"\tAttacker's lattice point As = {self.A @ self.s}")
        self.plot_single_point(self.K, s_=200, c="orange")


    def draw_sphere(self, center, r):
        self.plot_sphere(center, r)

    def middle_man_attack(self, cipherText):
        u = cipherText[0]
        v = cipherText[1]
        val = int((v - (u @ self.s)) % self.q)
        
        if ((val < (self.q)/4) or (val > 3*(self.q)/4)):
            #return 0
            print(highlight_red(white_text("Attacker decrypted 0")))
        else:
            #return 1
            print(highlight_red(white_text("Attacker decrypted 1")))

class Lattice(LatticeBase, GraphMixin):

    def __init__(self, n, m, q, provided_basis):
        super().__init__(n, m, q, provided_basis)
        self.graph_lattice_points()
        #self.plot_sphere([1, 1, 1], 4)
        #plt.show()
        #print(self.basis)


class LWEErrorMixin:

    def errEntries(self):
        '''
        n := # of rows
        pulled from the # of rows of A
        '''


        alpha = 0.001#random.random()
        while (alpha == 0.0): # ensures alhpa is in (0.0, 1.0) instead of [0.0, 1.0)
            alpha = random.random()

        #print(alpha)
        sigma = 1.0#(alpha * self.q)/((2*PI)**(0.5))
        err = np.round(np.random.normal(0, sigma, self.n)).astype(int)

        for _ in err:
            if (_ != 0):
               return err
        return self.errEntries()


class LWEBase(MathMixin, LWEErrorMixin, GeomMixin):

    def __init__(self, n, q):
        super().__init__()
        self.n = n
        self.q = q
        self.m = ceil(self.n*LOG(self.q))
        #print(self.m)
        self.A = rng.integers(0, self.q, (self.n, self.m))
        #print(self.A)
        #g=Gram_Schmidt(self.A.transpose())
        #G = g.orthogonal.values()
        #K = np.array([np.array(g_) for g_ in G])
        #print(sp.Matrix(self.A).rank())

        #output = (self.A.transpose())
        #self.lattice_vectors = []
        #for o in output:
        #    self.lattice_vectors.append(o)
        
        
        #self.A = self.lattice_vectors.transpose()
        self.s = rng.integers(0, self.q, self.m)
        #print(f"SECRET: s = {self.s}")
        #print(self.s)
        self.error = self.negative_wrap_point(self.errEntries())
        self.b = ((self.A @ self.s) + self.error) % self.q
        
        self.lattice_vectors = self.A.transpose()#np.array(self.lattice_vectors)
        self.lattice = Lattice(n, self.m, self.q, self.lattice_vectors)
        
       
        '''
        showing that multiple solutions exist (secret key, error) that enables decryption of message
        '''        

        #Bob = Attacker((self.A, self.b, self.q))


        self.lattice.plot_single_point((self.A @ self.s) % self.q,s_=200, c="green")

        self.sphere_center = (self.A @ self.s) % self.q
        #print(center)
        diff = self.centered_mod_diff(self.b, self.sphere_center)
        self.sphere_r = np.linalg.norm(diff)

        self.lattice.plot_sphere((self.A @ self.s) % self.q, self.sphere_r)
        lifted_b = self.sphere_center + diff
        self.lattice.plot_single_point(lifted_b, s_=200)
        hits = self.points_collide_sphere(self.sphere_center, self.sphere_r, self.lattice.points)
        LHS = Matrix(GF(q), [list(a) for a in (self.A)])


        '''
        #print(f"Actual A is {self.A}\n")
        print(f"Actual calculated error is: {self.error}\n\t||e|| = {highlight_yellow(str(self.norm(self.error)))}")
        #print(f"Actual secret is: {self.s}\n\t||s|| = {highlight_green(str(self.norm(self.s)))}")
        #print(f"Actual b is: {self.b}\n")
        print("Usable errors/secret keys...")
        self.messageBit = 0
        for h in hits:
            e_ = self.negative_wrap_point(self.b-h)
            if self.norm(e_) > self.norm(self.error):
                continue
            #RHS = vector(GF(q), list(self.b - e_))
            s_= np.array(LHS.solve_right(RHS))
            print(f"e_ ~= {e_}\n\t||e_|| = {highlight_yellow(str(self.norm(e_)))}")
            #print(f"b ~= {((self.A @ s_) + e_) % self.q}")
            u, v = self.cipherText()
            m_ = self.proxy_decrypt(u, v, s_)
            print(f"was able to retrieve: m_ = {m_}")
        '''

        #plt.show()
    public_key = lambda self: (self.A, self.b, self.q)
    def cipherText(self):
	       r = rng.integers(0, 2, self.n)
	       u = (r @ self.A) % self.q
	       v = ((r.transpose() @ self.b) + self.messageBit * self.q//2) % self.q
	       return (u, v)

    def proxy_decrypt(self, u, v, s_):
        val = float((v - (u @ np.array(s_))) % self.q)
        
        if ((val < (self.q)/4) or (val > 3*(self.q)/4)):
            return 0
        else:
            return 1

    def decrypt(self,u, v):
        val = (v - (u @ self.s)) % self.q
        if ((val < (self.q)/4) or (val > 3*(self.q)/4)):
            return 0
        else:
            return 1


class LWE(LWEBase):

    def __init__(self, n, q):
        super().__init__(n, q)
        self.messageBit = random.randint(0, 1)
        self.encryptedMessageBit = self.cipherText()
        #print(self.encryptedMessageBit)

        #Bob = Attacker(self.public_key())
        #Bob.draw_sphere(self.sphere_center, self.sphere_r)
        #Bob.plot_single_point(self.sphere_center, s_=200, c="green")
        #Bob.operate()
        #diff_ = self.centered_mod_diff(Bob.K, self.sphere_center)
        
        #self.lattice.plot_single_point(self.sphere_center + diff_, s_=50, c="orange")
        #Bob.middle_man_attack(self.encryptedMessageBit)
        self.decryptedMessageBit = self.decrypt(self.encryptedMessageBit[0], self.encryptedMessageBit[1])
        #print(f"{self.error[0]:.12f}")
        print(f"User retrieved = {self.decryptedMessageBit}")
        plt.show()

l = LWE(3, 11)
string_ ="captain@Defiant:~/Documents/Classes/LWE$ python3 visualization.py"
print(white_text("="*len(string_)))
