class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sort_nums = sorted(nums)
        left = 0
        right = len(sort_nums)-1
        while left <= right:
            if sort_nums[left] + sort_nums[right] == target:
                return [left, right]
            elif sort_nums[left] + sort_nums[right] > target:
                right -= 1
            else:
                left += 1
