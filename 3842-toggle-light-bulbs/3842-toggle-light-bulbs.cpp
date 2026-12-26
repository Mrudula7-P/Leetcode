class Solution {
public:
    vector<int> toggleLightBulbs(vector<int>& bulbs) {
        vector<int> arr(101, 0);
        vector<int> ans;
        for(int bulb : bulbs)
        {
            if(arr[bulb] == 0)
            {
                arr[bulb] = 1;
            }
            else arr[bulb] = 0;
        }
        
        for(int i = 1; i <= 100; i++)
        {
            if(arr[i] == 1) ans.push_back(i);
        }

        return ans;
    }
};