def check_even(n):
    return n%2==0;
   


n=int(input("Enter a number :"))
print(f"{n} is {'even' if check_even(n) else 'odd' }")