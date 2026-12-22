class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        mp = {}
        for i in s:
            mp[i] = mp.get(i, 0) + 1
        
        for i in t:
            mp[i] = mp.get(i, 0) - 1
            if mp[i] == 0:
                del mp[i]
            
        return not mp