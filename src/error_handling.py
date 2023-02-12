##
## EPITECH PROJECT, 2023
## MATHS [WSL: Ubuntu-22.04]
## File description:
## error_handling
##

from os import stat

def display_usage():
    print(
        "USAGE\n"
        "\t./309pollution n file x y\n"
        "\nDESCRIPTION\n"
        "\tn\tnumber of points on the grid axis\n"
        "\t\tfile csv file containing the data points x;y;p\n"
        "\tx\tabscissa of the point whose pollution level we want to know\n"
        "\ty\tordinate of the point whose pollution level we want to know"
        "\tn\tnumber of points needed to display the radius"
    )
    exit(0)


def get_nb_type(type, int_nb):
    try:
        type(int_nb)
        status = True
    except:
        status = False
    return status

def check_coord(x, y, size):
    if x < 0 or x > size - 2 or y < 0 or y > size - 2:
        return False


def args_handling(argv):
    if len(argv) == 2 and (argv[1] == "-h" or argv[1] == "-help"):
        return display_usage()
    if len(argv) != 5:
        raise TypeError
    if get_nb_type(int, argv[1]) == False or get_nb_type(str, argv[2]) == False:
        raise TypeError
    if get_nb_type(float, argv[3]) == False or get_nb_type(float, argv[4]) == False:
        raise TypeError
    if stat(argv[2]).st_size == 0:
        raise OSError
    if int(argv[1]) < 3:
        raise ValueError
    if check_coord(float(argv[3]) / (int(argv[1]) - 1), float(argv[4]) / (int(argv[1]) - 1),  int(argv[1])) == False:
        raise ValueError