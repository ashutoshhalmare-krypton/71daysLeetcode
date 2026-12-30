class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {} #stores number: index 

        for i, num in enumerate(nums):
            compliment = target - num 

            if compliment in seen:
                return [seen[compliment], i]

            seen[num] = i 