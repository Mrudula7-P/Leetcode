class Solution {
public:
    bool rotateString(string s, string goal) {
        if(s.length() != goal.length()) return false;
        if(s == goal) return true;

        int n = s.length();
        
        for(int i = 0; i < n; i++)
        {
            string x = s.substr(i, n - i) + s.substr(0, i);
            if(x == goal)
            {
                return true;
            }
        }
        return false;
        
    }
};