class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        rows, cols = len(matrix), len(matrix[0])
        row_zeros, col_zeros = set(), set()


        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == 0:
                    row_zeros.add(r)
                    col_zeros.add(c)

        for r in range(rows):
            for c in range(cols):
                if r in row_zeros or c in col_zeros:
                    matrix[r][c] = 0
        
        