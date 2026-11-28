#sum of array elements
arr = [10,20,30,40,50,60]
total = 0
for i in arr:
    total += i
print("Sum of array elements:", total)

#count of odd numbers in array
count = 0
for i in arr:
    if i%2 != 0:
        count += 1
print("Count of odd numbers in array:", count)

#two sum in sorted array
target = 40

left = 0 
right  = len(arr) -1

while left < right :
    total = arr[left] + arr[right]
    if total == target:
        print("Pair found:", arr[left], arr[right])
        break
    elif total < target:
        left += 1
    else:
        right -= 1

#
k = 3
window_sum = sum(arr[:k])
max_sum = window_sum

for i in range(k,len(arr)):
    window_sum += arr[i] - arr[i-k]
    max_sum = max(max_sum, window_sum)
print("Maximum sum of a subarray of size", k, "is:", max_sum)