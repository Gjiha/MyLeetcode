class Solution:
    def firstStableIndex(self, nums: list[int], k: int) -> int:
        n = len(nums)
        maxValue = nums[0]
        minList = [nums[n - 1]]

        for i in range(1, n):
            minList.append(min(minList[i-1], nums[n-1-i]))
                
        for i in range(n):
            maxValue = max(maxValue, nums[i])
            if maxValue - minList[n -1 -i] <= k:
                return i
        return -1
