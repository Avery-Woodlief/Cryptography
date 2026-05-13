import numpy as np
import random

class MathOps:
    generate_vector = lambda self,n: [random.randint(0, n**2) for _ in range(n)]
    norm = lambda self,v: np.linalg.norm(v)

    def dot(self,v, u):
        if (len(v) != len(u)):
            if (len(v) < len(u)):
                for _ in range(len(u)-len(v)):
                    v.append(0)
            else:
                for _ in range(len(v)-len(u)):
                    v.append(0)
        try:
            return v @ u
        except(TypeError):
            return np.array(v) @ np.array(u)
        except(ValueError):
            return None

    def special_sum(self,i, vectors, orthogonal):

        n = len(vectors["v1"])

        result = [0.0 for _ in range(n)]
        result = np.array(result)

        for j in range(1, i):
            denom = (self.norm(orthogonal[f"v{j}*"]) ** 2)
            numer = self.dot(vectors[f"v{i}"], orthogonal[f"v{j}*"])
            try:
                result += orthogonal[f"v{j}*"] * (numer/denom)
            except:
                return None
        return result


    def all_zero(self,vector):
        for _ in vector:
            if (_ != 0):
                return False
        return True


    def gram_schmidt(self):

        n = len(self.vectors)

        for vec in self.vectors:
            if (self.all_zero(vec)):
                print("found a vector of only zeros")
                print("generating new vector list...")
                self.vectors = [np.array(self.generate_vector(n)) for _ in range(n)]
                return self.gram_schmidt()

        vectors_={}
        for vec in self.vectors:
            idx = next(i for i, x in enumerate(self.vectors) if np.array_equal(x, vec))
            vectors_[f"v{idx + 1}"] = vec

        

        orthogonal={}
        orthogonal["v1*"] = vectors_["v1"]

        for i in range(2, n + 1): # stops at upper bound - 1
            try:
                SUM = self.special_sum(i, vectors_, orthogonal)
                if (SUM is None):
                    self.vectors = [np.array(self.generate_vector(n)) for _ in range(n)]
                    return self.gram_schmidt() 
                orthogonal[f"v{i}*"] = vectors_[f"v{i}"] - SUM
            except(KeyError):
                print("generated duplicate vectors in original list")
                print("generating new vector list...")
                self.vectors = [np.array(self.generate_vector(n)) for _ in range(n)]
                return self.gram_schmidt()

        return orthogonal

    def check_pairwise_orthogonal(self):
        if (self.orthogonal.values() == None):
            return False

        for o in self.orthogonal.values():
            for u in self.orthogonal.values():
                if (np.array_equal(o, u)):
                    continue
                else:
                    #print(o @ u)
                    if (abs(o @ u - 0) > 0.1e-1):
                        return False
        return True

class Gram_Schmidt(MathOps):

    def __init__(self, vectors):

        self.vectors = vectors
        self.orthogonal = self.gram_schmidt()
'''
g=Gram_Schmidt([np.array([1, 1, 1]), np.array([1, 2, 3]), np.array([0, 1, 1])])

def negative_wrap_val(val, q):
    return ((val + q//2) % q) - q//2

q=11
val = random.randint(0, 200)
print(f"val = {val}")
print(f"val = {negative_wrap_val(val, q)}")
print("========================================")
'''
