class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        if len(s) != len(goal):
            return False
        
        if s == goal:
            return True

        n = len(s)
        for i in range(1, n):
            x = s[i : ] + s[0 : i]
            if x == goal:
                return True
        return False