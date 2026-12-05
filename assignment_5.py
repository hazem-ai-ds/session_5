def sum_digits(n):
    if n == 0:
      return 0
    last_digit = n % 10
    remaining = n // 10

    return last_digit + sum_digits(remaining)

print(sum_digits(1234))
print(sum_digits(507))
print(sum_digits((9876)))
print(sum_digits(5))
print(sum_digits(0))

print("*" * 15)

def binary_search(arr, target, left=0, right=None):
   if right is None:
      right = len(arr)-1

   if left > right:
        return -1

   mid = (left+right) // 2
   print(mid)

   if arr[mid] == target:

        return mid

   if target < arr[mid]:
    return binary_search(arr, target, left, mid - 1)

   else:
      return binary_search(arr, target, mid+1,right )
      
arr = [2, 5, 8, 12, 16, 23, 38]
print(binary_search(arr,16 ))
print(binary_search(arr,2 ))
print(binary_search(arr,35 ))
print(binary_search(arr, 10))
print(binary_search([],5 ))
print(binary_search([7],7 ))