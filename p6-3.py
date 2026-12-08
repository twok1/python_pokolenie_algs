def max_digit(num):
    result = 0
    while num > 0:
        digit = num % 10
        if digit > result:
            result = digit
        num //= 10
    return result


def max_of_two(a, b):
    return max(a, b)

def max_of_four(a, b, c, d):
    return max_of_two(max_of_two(a, b), max_of_two(c, d))


from typing import List, Tuple

def golden_pairs(pairs: List[Tuple[int]]):
    result = 0
    for pair in pairs:
        a, b = max(pair), min(pair)
        result += (1.6 <= a / b <= 1.7)
    return result


from typing import List

def min_max_diff(nums: List[int]):
    minimum = maximum = nums[0]
    for num in nums:
        minimum = min(num, minimum)
        maximum = max(num ,maximum)
    return maximum - minimum

from typing import List

def can_nest(nums1: List[int], nums2: List[int]):
    return (min(nums1) > min(nums2) and max(nums1) < max(nums2)) or \
            (min(nums1) < min(nums2) and max(nums1) > max(nums2))
            
            

from typing import List

def max_to_min(nums: List[int]):
    minimum, maximum = min(nums), max(nums)
    i = 0
    while i < len(nums):
        if nums[i] == maximum:
            nums[i] = minimum
        i += 1
            
