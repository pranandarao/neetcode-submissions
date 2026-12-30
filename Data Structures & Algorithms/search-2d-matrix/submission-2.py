class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])

        l = 0
        r = rows * cols - 1

        print(rows, cols)
        print()

        while l <= r:
            m = int((l + r) / 2)

            m_i = m // cols
            m_j = m % cols

            print(l, r, m, m_i, m_j)

            num = matrix[m_i][m_j]

            if target < num:
                r = m - 1
            elif target > num:
                l = m + 1
            else:
                return True
        return False
        