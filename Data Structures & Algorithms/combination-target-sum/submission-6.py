class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        # We can keep choosing the same element, or choose another branch where we choose to add another element down the list
        # We keep adding until the current sum is less than or equal to the target
        # Once sum is greater, we end that branch and return
        # If sum is equal to target we add that subset
        nums.sort()
        subsets = []
        def getSum(nums, index, curSum, curArr):
            if index >= len(nums):
                return
            if curSum == target:
                subsets.append(curArr[:])
                return
            curElement = nums[index]
            if curElement + curSum > target:
                return
            curArr.append(curElement)
            getSum(nums, index, curSum + curElement, curArr)
            curArr.pop()
            getSum(nums, index + 1, curSum, curArr)
        getSum(nums, 0, 0, [])
        return subsets