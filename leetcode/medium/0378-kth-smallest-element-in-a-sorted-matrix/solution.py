class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        def fun(guess):
            col = 0
            row = n - 1
            count = 0
            while row >= 0 and col < m:
                if matrix[row][col] <= guess:
                    count = count + row + 1
                    col += 1
                else:
                    row -= 1
            return count
                    
        n = len(matrix)
        m = len(matrix[0])
        low = matrix[0][0]
        high = matrix[n - 1][m - 1]
        res = -1
        while low <= high:
            guess = (low + high) // 2
            ans = fun(guess)
            if ans < k:
                low = guess + 1
            else:
                res = guess
                high = guess - 1
        return res
