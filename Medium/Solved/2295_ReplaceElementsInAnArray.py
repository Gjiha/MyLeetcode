class Solution:

    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        dictOfPositions = {}
        for i, num in enumerate(nums):
            dictOfPositions[num] = i        

        for operation in operations:
            target, value = operation

            oldIndex = dictOfPositions[target]
            dictOfPositions.pop(target)

            dictOfPositions[value] = oldIndex
        
        newList = []

        newTuples = list(dictOfPositions.items())
        newTuples.sort(key = lambda x: x[1])
        for values in newTuples:
            newList.append(values[0])
        
        return newList
        
        
             
        
