class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
                //put into buckets
        unordered_map<string,vector<string>> mp;
        for (auto &s:strs) {
            string t = s;
            sort(t.begin(), t.end());
            mp[t].push_back(s);
        }

        //ungroup into vector
        vector<vector<string>> res;
        for (auto &[k,v]:mp){
            res.push_back(v);
        }

        return res;
    }
};
