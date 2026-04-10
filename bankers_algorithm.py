
def print_matrix(m): 
    for row in m: 
        print(row)

def is_safe(avail, max, alloc): 
    """
    Checks if system is in safe state
    returns True,[safe_sequence] if true, 
            False,[] if false

    """
    n = len(max)
    m = len(max[0])

    safe_sequence = [] 
 
    # Need Matrix (max - allocation) 
    need = [ 
        [max[i][j] - alloc[i][j] for j in range(m)] 
        for i in range(n) 
    ]

    

    
def main(): 
        
    n = 5 # Number of processes 
    m = 3 # Number of resource types


    # Available Vector
    available = [3, 3, 2] 

    # Max Matrix
    max = [ 
            [7, 5, 3], 
            [3, 2, 2], 
            [9, 0, 2], 
            [2, 2, 2], 
            [4, 3, 3], 
    ]

    # Allocation Matrix
    allocation = [
            [0, 1, 0],
            [2, 0, 0],
            [3, 0, 2],
            [2, 1, 1],
            [0, 0, 2],
    ] 




    print(is_safe(available,max,allocation))



if __name__ == "__main__": 
    main() 
