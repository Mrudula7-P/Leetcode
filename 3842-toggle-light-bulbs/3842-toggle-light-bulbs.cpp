class Solution {
public:
    vector<int> toggleLightBulbs(vector<int>& bulbs) {
        unordered_map<int, int> mp;
        for(int bulb : bulbs)
        {
            if(mp.find(bulb) == mp.end())
            {
                mp[bulb] = 1;
            }
            else
            {
                mp.erase(bulb);
            }
        }
        vector<int> arr;
        for(auto p : mp)
        {
            arr.push_back(p.first);
        }
        sort(arr.begin(), arr.end());
        return arr;
    }
};