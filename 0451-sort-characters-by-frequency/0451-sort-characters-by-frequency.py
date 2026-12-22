class Solution:
    def frequencySort(self, s: str) -> str:
        mp = {}
        for i in s:
            mp[i] = mp.get(i, 0) + 1
        
        x = []
        while mp:
            max_val = 0
            max_char = ''
            for k, v in mp.items():
                if v > max_val:
                    max_val = v
                    max_char = k
                
                elif v == max_val and ord(max_char) > ord(k):
                    max_char = k

            x.append(max_char * max_val)
            del mp[max_char]
        
        return "".join(x)