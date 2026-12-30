class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        set<int> s;

        for (auto i : nums) {
            cout << i << endl;
            if (s.count(i)) {
                return true;
            }
            s.insert(i);
        }
        return false;
    }
};