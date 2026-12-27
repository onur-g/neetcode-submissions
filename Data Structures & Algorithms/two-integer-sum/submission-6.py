class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        val_to_idx = {}
        for i in range(len(nums)):
            if target - nums[i] in val_to_idx:
                return [val_to_idx[target - nums[i]], i]
            else:
                val_to_idx[nums[i]] = i