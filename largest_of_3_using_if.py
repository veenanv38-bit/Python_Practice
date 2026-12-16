def largest_of_three(x,y,z):
    if(x>=y and x>=z):
        print(f"the largest number is {x}") 
    elif(y>=x and y>=z):
        print(f"the largest number is {y}") 
    else:
        print(f"the largest number is {z}") 


largest_of_three(35,45,20)
largest_of_three(55,23,90)
largest_of_three(1045,1065,2032)
largest_of_three(98,76,32)

    