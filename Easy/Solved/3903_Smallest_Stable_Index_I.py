class Solution:
    def firstStableIndex(self, nums: list[int], k: int) -> int:
        n = len(nums)
        maxList = [nums[0]]
        minList = [nums[n - 1]]

        for i in range(1, n):
            maxList.append(max(maxList[i-1], nums[i]))
            minList.append(min(minList[i-1], nums[n-1-i]))
                
        for i in range(n):
            if maxList[i] - minList[n -1 -i] <= k:
                return i
        return -1

nums = [5,0,1,4]
sol = Solution()
print(sol.firstStableIndex(nums, 3))