##
## EPITECH PROJECT, 2023
## 308reedpipes [WSL: Ubuntu-22.04]
## File description:
## runner
##

import math as m

class Runner:
    def __init__(self, argv):
        self.args = argv
        self.len_args = len(self.args)
        self.list_args = self.put_args_in_list()
        self.filename = self.list_args[1]
        self.len_content = 0
        self.file_content = []
        self.grid_size = int(self.list_args[0])
        self.x = float(self.list_args[2]) / (self.grid_size - 1)
        self.y = float(self.list_args[3]) / (self.grid_size - 1)

    def put_args_in_list(self):
        list_args = []
        for i in range(1, self.len_args):
            list_args.append(self.args[i])
        return list_args

    def get_file_content(self, nb_points):
        file = open(self.filename, "r")
        line_content = []
        
        for i in file:
            for j in range (0, nb_points):
                line_content.append(int(i.split(";")[j].strip("\n")))
            self.file_content.append((line_content))
            line_content = []
    
    def fill_grid(self, bezier):
        for i in range (len(self.file_content)):
            if self.file_content[i][0] < 0 or self.file_content[i][0] > self.grid_size - 1 or self.file_content[i][1] < 0 or self.file_content[i][1] > self.grid_size - 1:
                exit(84)
            bezier[self.file_content[i][1]][self.file_content[i][0]] = self.file_content[i][2]
            #print(bezier)
        return bezier
    
    def bezier_grid(self):
        bezier = []
        for i in range(0, self.grid_size):
            tmp = []
            for j in range (0, self.grid_size):
                tmp.append(0)
            bezier.append(tmp)
        return self.fill_grid(bezier)

    def bezier_surface(self):
        surface = 0
        
        for i in range (self.grid_size):
            for j in range (self.grid_size):
                res = self.polynomial(j, self.x) * self.polynomial(i, self.y)
                res *= self.bezier_grid()[i][j]
                surface += res
        return surface

    def runner(self):
        self.get_file_content(self.grid_size)
        bezier = self.bezier_grid()
        print(format(self.bezier_surface(), ".2f"))
    
    def polynomial(self, iteration, p):
        pol = int(m.factorial((self.grid_size - 1)) / (m.factorial(iteration) * m.factorial((self.grid_size - 1) - iteration)))
        #print(bernstein)
        #print(pow(p, iteration))
        return pol * ((pow(p, iteration))) * (pow((1 - p), ((self.grid_size - 1) - iteration)))