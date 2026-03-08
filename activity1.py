num = int(input("Enter a number: "))
digits = len(str(num))
resultNumber = 0
temp = num
while temp > 0:
    digit = temp % 10
    resultNumber += digit ** digits
    temp //=10
if num == resultNumber:
    print(num, "is an Armstrong number")
else:
    print(num, "is not an Armstrong Number")