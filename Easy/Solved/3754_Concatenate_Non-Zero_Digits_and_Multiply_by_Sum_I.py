class Solution:
    def sumAndMultiply(self, n: int) -> int:
        string = ''
        sumOfN = 0
        for char in str(n):
            if char != '0':
                string += char
            sumOfN += int(char)
            
        if string:
            return int(string)*sumOfN
        else:
             return 0