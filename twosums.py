number = [2,7,11,15]
number_reversed = number[::-1]
target = 9

for i in range(len(number)):
    if number[i] + number_reversed[i] == target:
        print(True)
    else:
        print(False)

