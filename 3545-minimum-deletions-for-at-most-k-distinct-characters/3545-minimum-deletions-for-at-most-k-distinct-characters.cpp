class Solution {
public:
    int minDeletion(string s, int k) {
        int n = s.size();
        unordered_map<char, int> mp;

        for(char c : s)
        {
            mp[c]++;
        }

        if(mp.size() <= k) return 0;

        int rem = mp.size() - k;
        int total = 0;

        while(rem)
        {
            int min_val = n;
            char min_char = ' ';
            for(auto it : mp)
            {
                char k = it.first;
                int v = it.second;
                if(min_val > v)
                {
                    min_val = v;
                    min_char = k;
                }
            }
            mp.erase(min_char);
            total += min_val;
            rem--;
        }
        return total;
    }
};