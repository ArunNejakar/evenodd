import sys

if len(sys.argv) > 1:
    numbers = sys.argv[1:]
    print("User provided input values:", numbers)
else:
    print("No input given - using default values:")
    numbers = ["1", "2", "3", "4", "5", "6"]  # default list

even_count = sum(1 for n in numbers if int(n) % 2 == 0)
odd_count = len(numbers) - even_count

print("Even Numbers:", even_count)
print("Odd Numbers:", odd_count)
