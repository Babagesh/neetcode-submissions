class Solution:

    def exist(self, board: List[List[str]], word: str) -> bool:
        # We do a bfs search on every square in the board
        # Once we traverse to a new square we check if its the next letter(index letter)
        # If it isn't we end the traversion and return false
        # If it is, we keep going
        # If the last index letter is same as the last index of the word(index == len(word)), we know we have reached the word and we return true
        def findWord(board, x, y, index, word, visited):
            if x < 0 or x >= len(board) or y < 0 or y >= len(board[0]):
                return False
            if index >= len(word):
                return True
            if board[x][y] == word[index] and index == len(word) - 1:
                return True
            if board[x][y] != word[index]:
                return False
            for new_x, new_y in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                new_coord = (x + new_x, y + new_y)
                if new_coord in visited:
                    continue
                visited.add(new_coord)
                found = findWord(board, x + new_x, y + new_y, index + 1, word, visited)
                if found:
                    return True
                visited.remove(new_coord)
            return False

        for i in range(len(board)):
            for j in range(len(board[0])):
                visited = set([(i, j)])
                wordFound = findWord(board, i, j, 0, word, visited)
                if wordFound:
                    return True
        return False