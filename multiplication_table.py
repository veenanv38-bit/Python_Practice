def multiplication_table(num,limit):
 
    for i in range(1,limit+1,1):
        result=i*num
        print(f"the multiplication table of {i} * {num} is {result}")


multiplication_table(3,20)