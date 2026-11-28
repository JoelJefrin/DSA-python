#Pre
arr = [2,4,6,8,10]

prefix = [0] * len(arr)
prefix[0] = arr[0]

for i in range(1, len(arr)):
    prefix[i] = prefix[i-1] + arr[i]
    
print(prefix)

left = 1
right = 3

if left == 0:
    result = prefix[right]

else:
    result = prefix[right] - prefix[left-1]

print("Sum of elements from index", left, "to", right, "is:", result)

#kadane's algorithm
arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

current_sum = arr[0]
max_sum = arr[0]

start = 0
temp_start = 0
end = 0

for i in range(1, len(arr)):

    if arr[i] > current_sum + arr[i]:
        current_sum = arr[i]
        temp_start = i
    else:
        current_sum += arr[i]

    if current_sum > max_sum:
        max_sum = current_sum
        start = temp_start
        end = i

print("Maximum Sum:", max_sum)
print("Subarray:", arr[start:end + 1])

#moving zeroes to the end of the array
arr = [0, 1, 0, 3, 12]

position = 0 #denotes the position of the next non-zero element

for i in range(len(arr)):

    if arr[i] != 0:

        arr[position], arr[i] = arr[i], arr[position]

        position += 1

print(arr)