nums = [1,2,3,4]

result = []

prefix = 1 
for i in range(len(nums)):
    result.append(prefix)
    prefix *= nums[i]
print(result)

postfix = 1
for i in range(len(nums) - 1, -1, -1):
    result[i] *= postfix
    postfix *= nums[i]
print(result)   