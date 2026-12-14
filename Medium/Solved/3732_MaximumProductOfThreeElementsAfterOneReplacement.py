class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        firstValue = 0
        secondValue = 0 
        valueToAdd = 0

        for num in nums:
            if abs(num) > abs(firstValue):
                secondValue = firstValue
                firstValue = num
            elif abs(num) > abs(secondValue):
                secondValue = num

        if firstValue * secondValue >= 0:
            valueToAdd = 100000
        else:
            valueToAdd = -100000

        return firstValue*secondValue*valueToAdd

