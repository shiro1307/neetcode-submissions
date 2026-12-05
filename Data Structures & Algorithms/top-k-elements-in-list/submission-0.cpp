class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
                //create frequency map
        unordered_map<int,int> mp;
        for (auto&x:nums){
            mp[x]++;
        }

        //create freq buckets
        vector<vector<int>>b(nums.size()+1);
        for (auto&[k,v]:mp){
            b[v].push_back(k);
        }

        //move thru buckets backwards, pick k freq elements, any ordered
        vector<int>res;
        for (int i=nums.size();i>0;i--){
            for (auto&x:b[i]){
                res.push_back(x);
                if (res.size()==k){
                    return res;
                }
            }
        }

        return {};
    }
};
