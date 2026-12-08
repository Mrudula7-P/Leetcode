class Solution {
public:
    int minimumAverageDifference(vector<int>& nums) {
        int min_value = INT_MAX;
        int index = -1;
        int n = nums.size();

        vector<long long> prefix(n);

        prefix[0] = nums[0];

        for(int i = 1; i < n; i++)
        {
            prefix[i] = nums[i] + prefix[i-1];
        }

        long long total = prefix[n-1];

        for(int i = 0; i < n; i++)
        {
            int left = prefix[i] / (i + 1);
            int right = (i == n-1) ? 0 : (total - prefix[i]) / (n - i - 1);

            int val = abs(left - right);

            if(val == 0) return i;

            if(min_value > val)
            {
                min_value = val;
                index = i;
            }

        }
        return index;
    }
};