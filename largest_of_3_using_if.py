def largest_of_three(x,y,z):
    if x>=y and x>=z :
        largest=x;
    elif y>=x and y>=z:
        largest=y;
    else:
        largest=z;
    print(f"the largest number is {largest}")

largest_of_three(35,45,20)
largest_of_three(55,23,90)
largest_of_three(1045,1065,2032)
largest_of_three(98,76,32)

    