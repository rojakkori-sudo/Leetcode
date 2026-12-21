
class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:

        original_color = image[sr][sc]

        if original_color == color:
            return image

        def recursion(sr, sc):

            if (sr < 0 or sr >= len(image) or
                sc < 0 or sc >= len(image[0]) or
                image[sr][sc] != original_color):
                return

            image[sr][sc] = color

            recursion(sr-1, sc)
            recursion(sr+1, sc)
            recursion(sr, sc+1)
            recursion(sr, sc-1)

        recursion(sr, sc)

        return image
