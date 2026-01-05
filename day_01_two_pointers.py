"""
DAY 1: Array Basics & Two Pointers
===================================

Learning Goals:
- Master two-pointer technique
- Understand in-place modifications
- Practice different pointer directions

Pattern: Two Pointers
-------------------
Two pointers is a technique where you use two pointers to traverse an array.

When to Use:
1. Array is sorted (or you can sort it)
2. Finding pairs/triplets with specific sum
3. Removing duplicates in-place
4. Partitioning or rearranging elements
5. Need O(1) extra space

Two Main Approaches:
1. OPPOSITE DIRECTION: Start from both ends, move toward center
   - Use when: Finding pairs, checking palindrome, two sum in sorted array
   
2. SAME DIRECTION (Fast & Slow): Both pointers move in same direction
   - Use when: Removing duplicates, moving elements, in-place modifications

"""

# ===========================================================================
# TEMPLATE 1: Two Pointers - Opposite Direction
# ===========================================================================

def two_pointers_opposite_template(arr, target):
    """
    When: Finding pairs with specific sum in SORTED array
    
    Time: O(n)
    Space: O(1)
    """
    left = 0
    right = len(arr) - 1
    
    while left < right:
        current = arr[left] + arr[right]
        
        if current == target:
            return [left, right]  # Found!
        elif current < target:
            left += 1  # Need larger value, move left pointer right
        else:
            right -= 1  # Need smaller value, move right pointer left
    
    return [-1, -1]  # Not found


# ===========================================================================
# TEMPLATE 2: Two Pointers - Same Direction (Fast & Slow)
# ===========================================================================

def two_pointers_same_direction_template(arr):
    """
    When: In-place modifications, removing elements
    
    Time: O(n)
    Space: O(1)
    
    Slow pointer: Position to place next valid element
    Fast pointer: Scans through array
    """
    slow = 0  # Points to position for next valid element
    
    for fast in range(len(arr)):
        if is_valid(arr[fast]):  # Your condition here
            arr[slow] = arr[fast]
            slow += 1
    
    return slow  # New length


def is_valid(element):
    """Define your condition here"""
    return True


# ===========================================================================
# PROBLEM 1: Two Sum (Easy)
# ===========================================================================

"""
Problem: Given a 1-indexed array of integers that is already sorted in 
non-decreasing order, find two numbers such that they add up to a specific 
target number.

Input: numbers = [2,7,11,15], target = 9
Output: [1,2]
Explanation: The sum of 2 and 7 is 9. Therefore, index1 = 1, index2 = 2.
We return [1, 2].

Constraints:
- 2 <= numbers.length <= 3 * 10^4
- Array is sorted in non-decreasing order
- -1000 <= numbers[i] <= 1000
- Only one valid answer exists

Hints:
1. Since array is SORTED, think about what happens when sum is too large/small
2. Use two pointers starting from opposite ends
3. If sum is too small, which pointer should move? Why?
4. If sum is too large, which pointer should move? Why?
5. When do you stop?

Your Approach:
- Which template fits? (opposite or same direction?)
- What are your pointer starting positions?
- How do you know when to move left vs right pointer?
- What's the time complexity? Space complexity?
"""

def two_sum(numbers, target):
    """
    Your solution here!
    
    Args:
        numbers: List[int] - sorted array
        target: int - target sum
    
    Returns:
        List[int] - indices (1-indexed)
    """
    # TODO: Implement your solution
    pass


# Test cases for Two Sum
if __name__ == "__main__":
    # Test Two Sum
    print("=== Testing Two Sum ===")
    print(two_sum([2, 7, 11, 15], 9))  # Expected: [1, 2]
    print(two_sum([2, 3, 4], 6))        # Expected: [1, 3]
    print(two_sum([-1, 0], -1))         # Expected: [1, 2]


# ===========================================================================
# PROBLEM 2: Remove Duplicates from Sorted Array (Easy)
# ===========================================================================

"""
Problem: Given an integer array nums sorted in non-decreasing order, remove 
the duplicates in-place such that each unique element appears only once. 
The relative order of the elements should be kept the same.

Return k after placing the final result in the first k slots of nums.

Input: nums = [1,1,2]
Output: 2, nums = [1,2,_]
Explanation: Your function should return k = 2, with the first two elements 
of nums being 1 and 2 respectively. It does not matter what you leave beyond 
the returned k.

Constraints:
- Modify the array in-place
- O(1) extra space
- Array is sorted

Hints:
1. Array is SORTED - all duplicates are next to each other
2. Use same direction (fast & slow) pointers
3. Slow pointer: where to place next unique element
4. Fast pointer: scans through array
5. When are two elements different?
6. When elements differ, what do you do?

Your Approach:
- Where do slow and fast pointers start?
- What's the condition to move slow pointer?
- When do you copy elements?
- What do you return?
"""

def remove_duplicates(nums):
    """
    Your solution here!
    
    Args:
        nums: List[int] - sorted array
    
    Returns:
        int - new length after removing duplicates
    
    Modifies nums in-place!
    """
    # TODO: Implement your solution
    # Edge case: what if nums is empty?
    
    pass


# Test cases for Remove Duplicates
if __name__ == "__main__":
    print("\n=== Testing Remove Duplicates ===")
    
    nums1 = [1, 1, 2]
    k1 = remove_duplicates(nums1)
    print(f"k = {k1}, nums = {nums1[:k1]}")  # Expected: k = 2, nums = [1, 2]
    
    nums2 = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    k2 = remove_duplicates(nums2)
    print(f"k = {k2}, nums = {nums2[:k2]}")  # Expected: k = 5, nums = [0, 1, 2, 3, 4]


# ===========================================================================
# PROBLEM 3: Move Zeroes (Easy)
# ===========================================================================

"""
Problem: Given an integer array nums, move all 0's to the end while 
maintaining the relative order of the non-zero elements.

Note: You must do this in-place without making a copy of the array.

Input: nums = [0,1,0,3,12]
Output: [1,3,12,0,0]

Input: nums = [0]
Output: [0]

Constraints:
- Must be in-place
- Maintain relative order of non-zero elements

Hints:
1. Similar to remove duplicates, but instead of removing, you're moving
2. Use same direction (fast & slow) pointers
3. Slow pointer: position for next non-zero element
4. Fast pointer: scans array
5. Two phases: 
   a) Move all non-zeros to front
   b) Fill rest with zeros
   
Alternative approach:
- When you find a non-zero at fast, swap with slow position
- This way you do it in one pass!

Your Approach:
- What's your condition for moving elements?
- Do you need two passes or one pass?
- Where does slow pointer start?
- What happens after the loop?
"""

def move_zeroes(nums):
    """
    Your solution here!
    
    Args:
        nums: List[int]
    
    Returns:
        None - modifies nums in-place
    """
    # TODO: Implement your solution
    pass


# Test cases for Move Zeroes
if __name__ == "__main__":
    print("\n=== Testing Move Zeroes ===")
    
    nums1 = [0, 1, 0, 3, 12]
    move_zeroes(nums1)
    print(nums1)  # Expected: [1, 3, 12, 0, 0]
    
    nums2 = [0]
    move_zeroes(nums2)
    print(nums2)  # Expected: [0]
    
    nums3 = [1, 2, 3]
    move_zeroes(nums3)
    print(nums3)  # Expected: [1, 2, 3]


# ===========================================================================
# PROBLEM 4: Container With Most Water (Medium)
# ===========================================================================

"""
Problem: You are given an integer array height of length n. There are n 
vertical lines drawn such that the two endpoints of the ith line are (i, 0) 
and (i, height[i]).

Find two lines that together with the x-axis form a container that contains 
the most water. Return the maximum amount of water a container can store.

Input: height = [1,8,6,2,5,4,8,3,7]
Output: 49
Explanation: The max area is between height[1]=8 and height[8]=7.
Area = min(8,7) * (8-1) = 7 * 7 = 49

Constraints:
- n == height.length
- 2 <= n <= 10^5
- 0 <= height[i] <= 10^4

Hints:
1. Use opposite direction pointers (start and end)
2. Area = min(height[left], height[right]) * (right - left)
3. Which pointer should you move?
   - If you move the pointer with LARGER height, can area increase? No!
   - You lose width AND height can only stay same or decrease
   - So move the pointer with SMALLER height (it might find a taller line)
4. Keep track of maximum area seen so far

Your Approach:
- What are the starting positions of pointers?
- How do you calculate current area?
- Which pointer to move and why?
- When do you stop?
- What do you return?

Visual Example:
height = [1,8,6,2,5,4,8,3,7]
          ^               ^  (start: left=0, right=8)
Area = min(1,7) * 8 = 8

height = [1,8,6,2,5,4,8,3,7]
            ^             ^  (move left since 1 < 7)
Area = min(8,7) * 7 = 49  (Better!)

height = [1,8,6,2,5,4,8,3,7]
            ^           ^    (move right since 7 < 8)
Area = min(8,3) * 6 = 18  (Worse)
... continue until left >= right
"""

def max_area(height):
    """
    Your solution here!
    
    Args:
        height: List[int] - array of heights
    
    Returns:
        int - maximum area
    """
    # TODO: Implement your solution
    pass


# Test cases for Container With Most Water
if __name__ == "__main__":
    print("\n=== Testing Container With Most Water ===")
    print(max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]))  # Expected: 49
    print(max_area([1, 1]))                        # Expected: 1
    print(max_area([4, 3, 2, 1, 4]))              # Expected: 16


# ===========================================================================
# KEY TAKEAWAYS
# ===========================================================================

"""
Two Pointers Pattern Summary:

1. WHEN TO USE:
   ✓ Array is sorted
   ✓ Finding pairs/triplets
   ✓ In-place modifications
   ✓ Need O(1) space

2. TWO APPROACHES:
   
   Opposite Direction:
   - Start: left=0, right=n-1
   - Use when: Finding pairs, checking conditions from both ends
   - Example: Two Sum, Container with Water
   
   Same Direction (Fast & Slow):
   - Start: slow=0, fast=0 (or fast=1)
   - Use when: In-place modifications, removing elements
   - Example: Remove Duplicates, Move Zeroes

3. COMPLEXITY:
   - Time: O(n) - each element visited once
   - Space: O(1) - only use two pointers

4. COMMON MISTAKES:
   - Forgetting to handle empty array
   - Moving wrong pointer
   - Not updating both pointer AND array
   - Off-by-one errors with indices

5. INTERVIEW TIPS:
   - Always clarify if array is sorted
   - Ask about modifying array in-place
   - Discuss time/space complexity
   - Test with edge cases:
     * Empty array
     * Single element
     * All same elements
     * All different elements
"""


# ===========================================================================
# PRACTICE EXERCISES
# ===========================================================================

"""
After solving the main problems, try these for extra practice:

1. Valid Palindrome (Easy)
   - Check if string is palindrome (opposite direction pointers)

2. Reverse String (Easy)
   - Reverse string in-place (opposite direction with swapping)

3. Sort Colors (Medium)
   - Sort array with 0s, 1s, 2s (THREE pointers!)

4. 3Sum (Medium)
   - Find triplets that sum to zero (two pointers + outer loop)

5. Trapping Rain Water (Hard)
   - Calculate trapped water (two pointers with heights)
"""


# ===========================================================================
# YOUR NOTES
# ===========================================================================

"""
Write your observations and learnings here:

What patterns did you notice?


Which problem was most challenging? Why?


What's one thing you'll remember about two pointers?


Any questions to review later?

"""
