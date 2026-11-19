
class Solution:
    def rob(self, nums: List[int]) -> int:

        if len(nums) == 1:
            return nums[0]
        prev = nums[0]
        prev2 = 0

        for index in range(1, len(nums)):
            pick = nums[index] + prev2
            not_pick = prev
            curr = max(pick, not_pick)
            prev2 = prev
            prev = curr

        return prev
