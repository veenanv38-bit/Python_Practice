def smallest_of_three(x,y,z):
    if x<=y and x<=z :
        smallest=x;
    elif  y<=z:
        smallest=y;
    else:
        smallest=z;
    print(f"the smallest number is {smallest}")

smallest_of_three(35,45,20)
smallest_of_three(55,23,90)
smallest_of_three(1045,1065,2032)
smallest_of_three(98,76,32)
