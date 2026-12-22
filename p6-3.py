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
            

def get_oldest(ages: dict):
    res_name = None
    res_age = float('-inf')
    for name, age in ages.items():
        if age > res_age:
            res_age, res_name = age, name
        elif age == res_age:
            res_name = min(name, res_name)
    return res_name


# print(get_oldest({'Тимур': 31, 'Валерий': 34, 'Артур': 24, 'Анастасия': 28, 'Антон': 21, 'Сослан': 27}))
# print(get_oldest({'Лариса': 35, 'Антон': 21, 'Сослан': 27, 'Тимур': 31, 'Артур': 41}))
# print(get_oldest({'Тимур': 31}))
# print(get_oldest({'Елисей': 49, 'Сидор': 31, 'Василиса': 21, 'Мирон': 40, 'Юрий': 26}))


def max_value(strings: list):
    result = -1
    for string in strings:
        if string.isdigit():
            f = int
        else:
            f = len
        result = max(result, f(string))
    return result

# print(max_value(['5', 't1m', '4', 'b33g33k', '2']))
# print(max_value(['7', '10', '13', '4', '2']))

def min_even_digit(num: int):
    result = float('+inf')
    while num > 0:
        sym = num % 10
        num //= 10
        if not sym % 2:
            result = min(result, sym)
    return -1 if result == float('+inf') else result


# print(min_even_digit(1))
# print(min_even_digit(8))
# print(min_even_digit(626262))
# print(min_even_digit(612))


def max_digits_sum(nums: list):
    def sums(val):
        start_val = val
        result = 0
        val = abs(val)
        while val > 0:
            result += val % 10
            val //= 10
        return (result, start_val)
    return max(nums, key = sums)


# print(max_digits_sum([10, 15, 22, 27, 14, 25]))
# print(max_digits_sum([10, 15, 1, 51, 6, 11]))
# print(max_digits_sum([-10, 10]))
# print(max_digits_sum([50, 0, 14, -2, 22, 41]))
# print(max_digits_sum([-11]))





def max_nearby_product(nums: list):
    max_comp = float('-inf')
    for i in range(len(nums) - 1):
        max_comp = max(max_comp, nums[i] * nums[i+1])
    return max_comp


# print(max_nearby_product([3, 1, 6, 4, -2, -7]))            # 6 и 4

def find_index_of_max(nums: list, reverse: bool=False):
    index_of_max = 0
    for num in range(1, len(nums)):
        if nums[num] > nums[index_of_max] and not reverse:
            index_of_max = num
        elif nums[num] >= nums[index_of_max] and reverse:
            index_of_max = num
    return index_of_max


# print(find_index_of_max([1, 5, 3, 2, 4]))
# print(find_index_of_max([7], reverse=True))
# print(find_index_of_max([-1, -1, -1, -1], reverse=True))


from collections import Counter

def find_number(nums: list):
    m = -1 
    c = Counter(nums)
    for k, v in c.items():
        if k == v:
            m = max(m, k)
    return m
    
# print(find_number([1, 2, 2, 3, 3, 3, 4, 4, 4, 4]))

def max_consecutive_ones(nums: list):
    max_ones = 0
    this_ones = 0
    for num in nums:
        if num == 0:
            this_ones = 0
        else:
            this_ones += 1
        max_ones = max(max_ones, this_ones)
    return max_ones


# print(max_consecutive_ones([1, 1, 0, 1, 1, 1]))
# print(max_consecutive_ones([1, 0, 1, 1, 0, 1]))
# print(max_consecutive_ones([0, 0, 0]))


def max_sum(nums: list):
    result = max(nums)
    return result if result <= 0 else sum(i for i in nums if i > 0)


def find_not_min_max(nums: list):
    candidate = float('-inf')
    ma, mi = float('-inf'), float('+inf')
    for num in nums:
        if mi < candidate < ma:
            return candidate
        ma = max(ma, num)
        mi = min(mi, num)
        
def find_not_min_max(nums: list):
    ma, mi = max(nums), min(nums)
    for num in nums:
        if mi < num < ma:
            return num
        
# print(find_not_min_max([1, 2, 3]))

def min_difference(num: int):
    divisors = tuple(i for i in range(1, num+1) if num // i == num / i)
    result = float('+inf')
    for i in range(len(divisors)-1):
        result = min(result, divisors[i+1] - divisors[i])
        if result == 1:
            break
    return result
    

# print(min_difference(18))
# print(min_difference(15))
# print(min_difference(25))


def  max_difference(nums: list):
    result = -1
    min_val = float('+inf')
    for i in range(len(nums)-1):
        min_val = min(nums[i], min_val)
        result = max(result, nums[i+1] - min_val)
    return result or -1

# print(max_difference([8, 2, 6, 5]))     # 6 - 2 = 4; 5 - 2 = 3
# print(max_difference([2, 6, 3, 11]))    # 6 - 2 = 4; 3 - 2 = 1; 11 - 2 = 9; 11 - 6 = 5; 11 - 3 = 8
# print(max_difference([7, 5, 4, 1]))     # в списке нет подходящих пар
# print(max_difference([1, 2]))           # 2 - 1 = 1
# print(max_difference([1, 1]))


def get_closest_element(nums: list, target: int):
    dest, result = float('+inf'), float('-inf')
    for num in nums:
        if abs(num - target) < dest:
            dest = abs(num - target)
            result = num
        elif abs(num - target) == dest:
            result = max(num, result)
    return result

# print(get_closest_element([1, 2, 3, 4], 5))
# print(get_closest_element([1, -1, 3], 0))
# print(get_closest_element([5, 4, 3, 2, 1], 3))


def steps_to_max(nums: list):
    this_max = max(nums)
    steps = 0
    for num in nums:
        steps += this_max - num
    return steps
        
# print(steps_to_max([2, 3, 4]))    # 2 -> 3 -> 4; 3 -> 4
# print(steps_to_max([3, 2, 3]))    # 2 -> 3


def max_divider(nums: list):
    divider = min(nums)
    for num in nums:
        if num // divider != num / divider:
            return -1
    return divider

# print(max_divider([8, 16, 20, 4, 12]))

def max_ascending_sum(nums: list):
    this_sum = 0
    max_sum = 0
    prev_num = nums[0]
    for num in nums:
        if num <= prev_num:
            this_sum = 0
        this_sum += num
        max_sum = max(max_sum, this_sum)
        prev_num = num
    return max_sum

# print(max_ascending_sum([1, 2, 3, 5, 1, 5]))            # 1 + 2 + 3 + 5 = 11; 1 + 5 = 6

def max_sum(nums: list):
    result = -1
    this_sum = 0
    prev_num = 0
    for num in nums:
        if num >= 0:
            this_sum += num
        elif num < 0:
            if prev_num:
                result = max(result, this_sum)
            prev_num = num
            this_sum = 0
    return result


# print(max_sum([1, -2, -3, 4]))              # сумма между -2 и -3 равна 0
# print(max_sum([1, -2, -3, 4]))              # сумма между -2 и -3 равна 0
# print(max_sum([-1, 2, 3, -5, 6, 7, -8]))    # сумма между -1 и -5 равна 5; сумма между -5 и -8 равна 13


def restore_values(nums: list):
    min_val = min(nums) // 2
    for i in range(len(nums)):
        nums[i] -= min_val
    return nums


def max_sum(pairs: tuple):
    result = 0
    alt = 0
    for pair in pairs:
        result += max(pair)