class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Dictionary to store the number and its index
        seen = {}
        
        for index, num in enumerate(nums):
            # Calculate the required number to reach the target
            complement = target - num
            
            # If the complement is already in our map, we found the pair
            if complement in seen:
                return [seen[complement], index]
            
            # Otherwise, store the current number and its index
            seen[num] = index
