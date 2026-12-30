class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        targets = {}
        for i in range(len(nums)):
            if target - nums[i] not in targets:
                targets[nums[i]] = i
            else:
                return [targets[target - nums[i]],i]
        