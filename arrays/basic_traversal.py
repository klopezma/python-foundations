# this function is supposed to loop through the list, and print each element on its own line
def print_elements(arr):
    for element in arr:
        print(element)

    # DSA oriented approach
    # for i in range(len(arr)):
    # print(arr[i]) 

if __name__ == "__main__":
    nums = [3, 7, 1, 9]
    print_elements(nums)


# this function loops through the array and return the sum of the elements
def sum_elements(arr):
    total = 0
    for element in arr:
        total = total + element
    return total


if __name__ == "__main__":
    nums = [3, 7, 1, 9]
    result = sum_elements(nums)
    print(result)


# this function returns the max value in an array
def max_element(arr):
    if len(arr) == 0:
        return None # or raise error
    
    max_value = arr[0] # start with first element

    for element in arr:
        if element > max_value:
            max_value = element

    return max_value

if __name__ == "__main__":
    nums = [3, 7, 1, 9]
    max = max_element(nums)
    print(max)

def contains_element( arr, target):
    for element in arr:
        if element == target:
            return True
        
    return False

if __name__ == "__main__":
    nums = [5, 8, 2]
    print(contains_element(nums, 2))
