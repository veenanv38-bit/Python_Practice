
def factorial(n):
    if n == 0:            # base case
        return 1
    a= n * factorial(n - 1);
    print(a);
    return a ;
p=factorial(10);



