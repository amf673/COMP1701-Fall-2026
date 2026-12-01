#
# Ways to iterate through a list or a string
#
# COMP 1701
# 
def main():
    
    a_list = [1, 1, 2, 3, 5, 8, 13, 21, 33, 54]
    
    # Iterate through the list 1) while loop  
    i = 0
    while i < len( a_list):
        print( a_list[i], " ", end="")
        i = i + 1
    print( "\n-------")
    
    # Iterate through the list 2) for loop   
    for i in range( 0, len( a_list)):
        print( a_list[i], " ", end="")
    print( "\n-------")
    
    # Iterate through the list 3) for interator 
    for num in a_list: 
        print( num, " ", end="")
    print( "\n-------")
    
    ## Exactly the same for strings:
    
    hw = "Hello, World!"
    
    # Iterate through the string 1) while loop  
    i = 0
    while i < len( hw):
        print( hw[i], " ", end="")
        i = i + 1
    print( "\n-------")

    
    # Iterate through the list 2) for loop   
    for i in range( 0, len( hw)):
        print( hw[i], " ", end="")
    print( "\n-------")
    
        # Iterate through the list 3) for interator 
    for ch in hw: 
        print( ch, " ", end="")
    print( "\n-------")
    
      
main()
