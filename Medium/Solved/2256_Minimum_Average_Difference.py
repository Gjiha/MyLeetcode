class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        partialSums = []
        for num in nums:
            if not partialSums:
                partialSums = [num]
            else:
                partialSums.append(num + partialSums[-1])

        minAvg = (float('inf'), 0)
        for i in range(len(nums)):
            firstAvg = partialSums[i]//(i+1)
            if i == n - 1:
                secondAvg = 0
            else:
                secondAvg = (partialSums[-1] - partialSums[i]) // (n - i - 1)

            newAvg = abs(firstAvg -secondAvg)

            if newAvg < minAvg[0]:
                minAvg = (newAvg, i)

        return minAvg[1]

sol = Solution()
print(sol.minimumAverageDifference([2,5,3,9,5,3]))
