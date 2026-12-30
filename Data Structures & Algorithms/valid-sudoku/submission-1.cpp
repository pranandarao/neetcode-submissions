class Solution {
public:
    bool isValidSudoku(vector<vector<char>>& board) {
        unordered_set<char> s = {};
        
        // checking rows
        for (int i = 0; i < 9; i++) {
            for (int j = 0; j < 9; j++) {
                if (board[i][j] != '.' && s.count(board[i][j])) {
                    return false;
                }
                s.insert(board[i][j]);
            }
            s = {};
        }

        //checking columns
        for (int j = 0; j < 9; j++) {
            for (int i = 0; i < 9; i++) {
                if (board[i][j] != '.' && s.count(board[i][j])) {
                    return false;
                }
                s.insert(board[i][j]);
            }
            s = {};
        }

        //checking boxes
        char c;
        for (int x = 0; x < 3; x++) {
            for (int y = 0; y < 3; y++) {
                for (int i = 0; i < 3; i++) {
                    for (int j = 0; j < 3; j++) {
                        c = board[x * 3 + i][y * 3 + j];
                        if (c != '.' && s.count(c)) {
                            return false;
                        }
                        s.insert(c);
                    }
                }
                s = {};
            }
        }

        return true;
    }
};
