class Solution:
    def largestOddNumber(self, num: str) -> str:
        for i in range(len(num) - 1, -1, -1):
            ele = ord(num[i]) - ord('0')
            if ele % 2:
                return num[0:i+1]
        return ""