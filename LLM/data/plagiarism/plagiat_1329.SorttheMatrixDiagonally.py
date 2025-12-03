from typing import List

class Solution:
    def diagonalSort(self, matrix: List[List[int]]) -> List[List[int]]:
        self.num_rows = len(matrix)
        self.num_cols = len(matrix[0])
        self._process_diagonals(matrix)
        return matrix

    def _process_diagonals(self, matrix: List[List[int]]):
        c = self.num_cols
        for r in range(self.num_rows):
            # Sort diagonals starting on the first row
            temp_col = c
            while temp_col:
                temp_col -= 1
                self._sort_diagonal(matrix, r, temp_col)
            # Additionally sort remaining diagonal from current row
            self._sort_diagonal(matrix, r, temp_col)

    def _sort_diagonal(self, matrix: List[List[int]], r: int, c: int):
        diag_elems = []
        rr, cc = r, c
        # Collect all diagonal elements
        while rr < self.num_rows and cc < self.num_cols:
            diag_elems.append(matrix[rr][cc])
            rr += 1
            cc += 1
        diag_elems.sort()
        # Put back in place
        while rr > r and cc > c:
            rr -= 1
            cc -= 1
            matrix[rr][cc] = diag_elems.pop()