#
# Code practise 1
# COMP 1701

import math

def euclidean_distance( x1:float, y1: float, x2:float, y2:float) -> float:
    """ return the Euclidean distance between two points. """
    
    a = x2 - x1
    b = y2 - y1
    c = math.sqrt(( a**2 + b**2) )
    
    return c


def manhattan_distance( x1:float, y1: float, x2:float, y2:float) -> float:
    """ return the Manhattan distance between two points. """
    
    a = x2 - x1
    b = y2 - y1
    c = a + b
    
    return c


def distance( x1:float, y1: float, x2:float, y2:float, method:str) -> float:
    """ Return either the Manhattan or the Euclidean distance """
    
    if method == "E":
        distance = euclidean_distance( x1, y1, x2, y2)
    else:
        distance = manhattan_distance( x1, y1, x2, y2)
    
    return distance


def row( table:list, row:int) -> list:
    """ return row 'row' from the table """
    
    return table[row]


def column( table:list, col:int) -> list:
    """ return the column 'col' from the table """
    
    column = []
    for i in range( 0, len( table)):
        column.append( table[i][col])
        
    return column

def pr_table( table:list)->None:
    """ print the list of lists """
    
    for row in table:
        for col in row:
            print( f"{col:5}", end=" ")
        print()


def main():
    # some minimal testing. 
    print( distance( 0, 0, 4, 3, "E"))
    print( distance( 0, 0, 4, 3, "M"))
    
    table = [[3,7,8], [12,9,11], [9,1,21], [5,4,3]]
    pr_table( table) 
        
    print( row( table, 2))
    print( column( table, 1))
    
main()
