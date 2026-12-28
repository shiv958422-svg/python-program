
# Reverse 3-digit number

n = int(input("Enter 3 digit number: "))

d1 = n // 100
d2 = (n % 100) // 10
d3 = n % 10

rev = d3 * 100 + d2 * 10 + d1 * 1

print("Reverse number:", rev)