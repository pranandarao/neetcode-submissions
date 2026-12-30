class Solution {
public:
    bool isAnagram(string s, string t) {
        bool erased = false;
        for (int i = 0; i < s.length(); i++) {
            char curr = s[i];
            erased = false;
            if (t == "") {
                return false;
            }
            for (int j = 0; j < t.length(); j++) {
                if (curr == t[j]) {
                    t.erase(j, 1);
                    erased = true;
                    break;
                }
            }
            if (erased = false) {
                return false;
            }
            // cout << t << endl;
        }
        if (t == "") {
            return true;
        }
        return false;
    }
};
