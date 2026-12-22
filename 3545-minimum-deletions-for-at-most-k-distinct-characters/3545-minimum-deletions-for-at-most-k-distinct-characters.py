class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        n = len(s)
        mp = {}
        for i in range(n):
            mp[s[i]] = mp.get(s[i], 0) + 1
        
        if len(mp) <= k:
            return 0
        
        rem = len(mp) - k
        total = 0
        while rem:
            min_val = n
            min_char = ""
            for k, v in mp.items():
                if v < min_val:
                    min_val = v
                    min_char = k

            del mp[min_char]
            total += min_val
            rem -= 1
        
        return total