class Solution {
public:
    int removeDuplicates(vector<int>& nums) {
        int c = nums[0];
        int l = 1;
        int r = 1;
        for (r = 1; r < nums.size(); r++) {
            if (nums[r] != c) {
                c = nums[r];
                nums[l++] = c;
                cout << c << " " << l << endl;
            }
        }
        return l;
    }
};