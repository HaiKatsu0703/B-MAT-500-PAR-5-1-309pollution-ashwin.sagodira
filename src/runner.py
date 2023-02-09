##
## EPITECH PROJECT, 2023
## 308reedpipes [WSL: Ubuntu-22.04]
## File description:
## runner
##


class Runner:
    def __init__(self, argv):
        self.args = argv
        self.len_args = len(self.args)
        self.list_args = self.put_args_in_list()
        self.filename = self.list_args[1]
        self.len_content = 0
        self.file_content = []
        self.grid_size = int(self.list_args[0])
        self.x = int(self.list_args[2])
        self.y = int(self.list_args[3])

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
    
    def bezier_grid(self):
        bezier = []
        for i in range(0, self.grid_size):
            tmp = []
            for j in range (0, self.grid_size):
                tmp.append(0)
            bezier.append(tmp)
        for i in range (len(self.file_content)):
            bezier[self.file_content[i][1]][self.file_content[i][0]] = self.file_content[i][2]
            #print(bezier)
        return bezier

    def runner(self):
        self.get_file_content(self.grid_size)
        bezier = self.bezier_grid()