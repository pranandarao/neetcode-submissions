class Solution {
public:
    vector<int> productExceptSelf(vector<int>& nums) {
        vector<int> left(nums.size());
        vector<int> right(nums.size());

        int c = 1;
        for (int i = 0; i < nums.size(); i++) {
            left[i] = c;
            c *= nums[i];
        }

        c = 1;
        for (int i = nums.size() - 1; i >= 0; i--) {
            right[i] = c;
            c *= nums[i];
        }

        vector<int> out(nums.size());

        for (int i = 0; i < nums.size(); i++) {
            out[i] = left[i] * right[i];
        }

        return out;
    }
};
