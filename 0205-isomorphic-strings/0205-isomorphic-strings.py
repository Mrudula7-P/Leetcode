class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        mps = {}
        mpt = {}
        for i in range(len(s)):
            if s[i] in mps:
                if mps[s[i]] != t[i]:
                    return False 
            else:
                mps[s[i]] = t[i]
            
            if t[i] in mpt:
                if mpt[t[i]] != s[i]:
                    return False 
            else:
                mpt[t[i]] = s[i]
            
        return True