def is_perfect_number(num):
    if num <= 0:
        return False
    
    divisors_sum = sum(i for i in range(1, num) if num % i == 0)
    return divisors_sum == num

# Input from the user
number = int(input("Enter a number: "))

if is_perfect_number(number):
    print(f"{number} is a perfect number.")
else:
    print(f"{number} is not a perfect number.")

