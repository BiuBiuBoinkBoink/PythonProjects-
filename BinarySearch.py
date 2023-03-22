


# Create a function that contain a list and a target perimeter 
# Recreating the proceess or binary search 
# set up multiple variables: initial size, middle , end, steps 
# recursion or while loop 
# using i += 
# track the target position 





def binary_search(list, element): 
    middle = 0
    start = 0 
    end = len(list)
    steps = 0 

    while(start <= end):
        print("Step", steps, ":", str(list[start:end + 1]))

        steps = steps + 1 
        middle = (start + end) // 2 
        
        if element == list[middle]:
            return middle
        if element < list[middle]:
            end = middle
        else:
            start = middle + 1 


    return -1 





AList = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
target = 15


binary_search(AList, target)




