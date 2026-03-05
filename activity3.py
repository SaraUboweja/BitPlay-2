def findTwoOddNumbers(arr, size):
    xor_result = 0
    for num in arr:
        xor_result ^=num
    set_bit = xor_result & -xor_result
    num1=0
    num2=0
    for num in arr:
        if num & set_bit:
            num1 ^=num
        else:
            num2 ^=num
    print("The two odd-occurring numbers are: ", num1, "and", num2)
size=int(input("Enter the size of the array: "))
array = []
print("Enter the elements of the array: ")
for _ in range(size):
    element=int(input())
    array.append(element)