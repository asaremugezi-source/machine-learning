import random
import math
import time
class matrix:
    def __init__(self, M):
        self.M = M
        self.cols = len(M[0])
        self.rows = len(M)
        
    def transpose(self):
        return matrix([[self[i,j] for i in range(self.rows) ] for j in range(self.cols)])
        
        
    def __add__(self,M2):
        if self.cols == M2.cols and self.rows == M2.rows:
            return matrix([[self.M[i][j] + M2.M[i][j] for j in range(self.cols)] for i in range(self.rows)])
        else:
            raise ValueError("rows", self.rows, M2.rows, "columns", self.cols, M2.cols)
    def __mul__(self,M2):
        if self.cols == M2.rows:
            A = []
            for i in range(self.rows):
                row = []
                for j in range(M2.cols):
                    row.append(sum([self.M[i][k]*M2.M[k][j] for k in range(self.cols)]))
                A.append(row)
            return matrix(A)
        else:
            raise ValueError ("Matrices need to be compatable", self.cols, M2.rows)

    def __str__(self):
        x = ""
        for row in self.M:
            if x != "":
                x += "\n"
            if self.cols <= 20:
                x += str(row)
            else:
                x += "[" + str(row[0]) + " ... " + str(row[-1]) + "]"
        return x

    def __repr__(self):
        return self.__str__()

    def __getitem__(self, index):
        try:
            
            return self.M[index[0]][index[1]]
        except TypeError:
            try:
                return self.M[index][0]
            except IndexError:
                return self.M[0][index]
        except IndexError:
            raise IndexError(self.M,index, self.rows, self.cols)
        
    def __setitem__(self, index, value):
        try:
            self.M[index[0]][index[1]] = value
        except TypeError:
            try:
                self.M[index][0] = value
            except IndexError:
                self.M[0][index] = value

class neural_network:          
    def __init__(self, layout):
        self.activations = []
        self.depth = len(layout)-1
        self.layers = []
        for i in layout:
            try:
                scale_factor = (6./(previous+i))**.5
                y = matrix([[(random.uniform(-1,1))*scale_factor for a in range(i)] for j in range(previous)])
                self.layers.append(y)
            except UnboundLocalError:
                pass
            previous = i+1
            
    def output(self, value):
        self.activations = []
        for i in range(self.depth):
            value.M[0].append(1)
            self.activations.append(value.M[0])
            value.cols += 1
            value *= self.layers[i]
            if i == self.depth - 1:
                return value
            for j in range(value.cols):
                value[j] = (value[j] > 0)*value[j]

    def evaluate(self, reward, learning_rate = 2**-16, clip_value = 1.0):
        while True:
            index = len(self.activations)-1
            a = self.layers[index].transpose()
            try:
                x = self.activations.pop()
            except IndexError:
                return
            for i in range(self.layers[index].rows):
                for j in range(self.layers[index].cols):
                    nudge = (learning_rate)*(reward[j])*x[i]
                    self.layers[index][i,j] -= nudge 
                    if self.layers[index][i, j] > clip_value:
                        self.layers[index][i, j] = clip_value
                    elif self.layers[index][i, j] < -clip_value:
                        self.layers[index][i, j] = -clip_value
                        
            del(reward.M[0][-1])
            reward.cols -= 1
            reward *= a
            index -= 1

                

A = neural_network([1,10,100,10,1])
count = 0
loss = 1
total = 0
full_score = 0
flag = True
prev_total = -1
while True:
    """
    xor = (x[0] ^ x[1])
    AND = x[0] and x[1]
    """
    a = A.output(matrix([[total]]))
    choice = random.uniform(0,1)
    if a[0] > choice:
        roll = random.randint(1,6)
        scale = total*(roll == 1) + roll*(roll != 1)
        total = (roll != 1)*(total+roll)
        goal = roll != 1
    else:
        goal = 0
        scale = total
        full_score += total
        total = 0
    if a[0] < 0:
        goal = 2**-4
        scale = 2**8
    A.evaluate(matrix([[scale*(a[0]-goal),0]]))
    count += 1
    if count % 10000 == 0:
        flag = True
        print()
    if flag:
        if total > prev_total:
            print(scale, total, round(a[0],4), int(a[0] > choice))
            prev_total = total
        else:
            flag = False
            prev_total = -1
        
    
    
            


