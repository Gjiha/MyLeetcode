class Solution:
    def sequentialDigits(self, low: int, high: int) -> list[int]:
        string = '123456789'
        maxSize = len(str(high))
        minSize = len(str(low))

        result = []
        size = minSize
        while size <= maxSize + 1:
            i = 0
            while size + i <=  len(string):
                num = int(string[i:size+i])
                if  low <= num <= high:
                    result.append(num)
                i += 1
            size += 1
        
        return result