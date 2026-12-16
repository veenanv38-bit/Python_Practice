def sum_of_digits(x):
    y=0
    for d in str(x):
        y+=int(d)
    print(f"The sum of {x} is  {y}")
    return (y)

sum_of_digits(1234)

sum_of_digits(846)
sum_of_digits(501)