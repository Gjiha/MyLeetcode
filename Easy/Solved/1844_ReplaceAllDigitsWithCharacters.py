class Solution:

    def shift(self, c: str, x: int):1844. Replace All Digits with Characters
        return chr(ord(c) + x)

    def replaceDigits(self, s: str) -> str:
        lastChar = ''
        lastInt = 0
        newStr=''

        for value in s :
            try:
                lastInt = int(value)
                newStr += self.shift(lastChar, lastInt)
            except ValueError:
                lastChar = value
                newStr += value
        return newStr
