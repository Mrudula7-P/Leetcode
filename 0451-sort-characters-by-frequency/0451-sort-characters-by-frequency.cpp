class Solution {
public:
    string frequencySort(string s) {
        unordered_map<char,int> freqvec;
        for(int i=0;i<s.length();i++)
        {
            freqvec[s[i]]++;
        }

        vector<pair<char,int>> vec(freqvec.begin(),freqvec.end());

        sort(vec.begin(),vec.end(),[](pair<char,int>&a,pair<char,int>&b){
            if(a.second==b.second){
                return a.first<b.first;
            }
            return a.second>b.second;
        });
        string ans="";

        for(auto &p:vec)
        {
            ans.append(p.second,p.first);
        }
        return ans;
    }
};