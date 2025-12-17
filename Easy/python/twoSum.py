"""
    Given an array of integers nums and an integer target, return the indices i and j such that nums[i] + nums[j] == target and i != j.

    You may assume that every input has exactly one pair of indices i and j that satisfy the condition.

    Return the answer with the smaller index first.

    Example 1:

    Input: 
    nums = [3,4,5,6], target = 7

    Output: [0,1]
    Explanation: nums[0] + nums[1] == 7, so we return [0, 1].

    Example 2:

    Input: nums = [4,5,6], target = 10

    Output: [0,2]
    Example 3:

    Input: nums = [5,5], target = 10

    Output: [0,1]
    Constraints:

    2 <= nums.length <= 1000
    -10,000,000 <= nums[i] <= 10,000,000
    -10,000,000 <= target <= 10,000,000
    Only one valid answer exists.

"""

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        
        # Create a hashmap to store the indices of the numbers seen
        seen = {}
        
        # Iterate through the list of numbers
        for i in range(len(nums)):
            # Check if nums[i] is in the hashmap
            if nums[i] in seen:
                # If it is, return the indices
                return [seen[nums[i]], i]
            else:
                # If it is not, store the index of the complement (target - nums[i])
                seen[target-nums[i]] = i 
        # If no pair is found, return an empty list
        return []
    
    
# Time Complexity: O(n)
# Space Complexity: O(n)

if __name__ == "__main__":
    solution = Solution()
    # Test cases
    print(solution.twoSum([3,4,5,6], 7))  # Output: [0,1]
    print(solution.twoSum([4,5,6], 10))   # Output: [0,2]
    print(solution.twoSum([5,5], 10))     # Output: [0,1]
    print(solution.twoSum([2,7,11,15], 8)) # Output: []