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
        self.file_content = {}
        self.len_content = 0

    def put_args_in_list(self):
        list_args = []
        for i in range(1, self.len_args):
            list_args.append(self.args[i])
        return list_args

    #def get_file_content(self):
    #    print(self.filename)
    #    with open(self.filename, "r") as f:
    #        self.file_content = f.readlines()
    #        print(self.file_content)
    #        self.len_content = len(self.file_content)

    def runner(self):
        print(self.list_args)
        

# Memo: Subject example
#
#./308reedpipes 1.5 2 2 2 5 11
# vector result: [0.0, 0.0, 0.0, 0.2, 0.0]
# abscissa: 0.0 cm radius:  1.5 cm
# abscissa: 2.0 cm radius:  1.7 cm
# abscissa: 4.0 cm radius:  1.9 cm
# abscissa: 6.0 cm radius:  2.1 cm
# abscissa: 8.0 cm radius:  2.1 cm
# abscissa: 10.0 cm radius: 2.0 cm
# abscissa: 12.0 cm radius: 1.8 cm
# abscissa: 14.0 cm radius: 1.8 cm
# abscissa: 16.0 cm radius: 2.4 cm
# abscissa: 18.0 cm radius: 3.5 cm
# abscissa: 20.0 cm radius: 5.0 cm
#
#
# ./308reedpipes 2 3 2 4 5 13
# vector result: [0.0, -0.2, 0.3, -0.1, 0.0]
# abscissa: 0.0 cm radius: 2.0 cm
# abscissa: 1.7 cm radius: 2.6 cm
# abscissa: 3.3 cm radius: 3.0 cm
# abscissa: 5.0 cm radius: 3.0 cm
# abscissa: 6.7 cm radius: 2.6 cm
# abscissa: 8.3 cm radius: 2.2 cm
# abscissa: 10.0 cm radius: 2.0 cm
# abscissa: 11.7 cm radius: 2.4 cm
# abscissa: 13.3 cm radius: 3.2 cm
# abscissa: 15.0 cm radius: 4.0 cm
# abscissa: 16.7 cm radius: 4.5 cm
# abscissa: 18.3 cm radius: 4.8 cm
# abscissa: 20.0 cm radius: 5.0 cm