class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        m = len(image)
        n = len(image[0])
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        if image[sr][sc] == color:
            return image

        def dfs(r, c):
            curr = image[r][c]
            image[r][c] = color

            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and image[nr][nc] == curr:
                    dfs(nr, nc)
        
        dfs(sr, sc)

        return image


