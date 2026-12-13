class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        def navigate(i, j, visited, word, board):
            
            ...
            if len(word) == 0:
                return True
            if visited[i][j]:
                return False
            if board[i][j] != word[0]:
                return False
            print(i,j, board[i][j])
            visited[i][j] = True
            if len(word) == 1:
                return True

            ans = False
            if i - 1 >= 0:
                print("up")
                ans = ans or navigate(i-1, j, visited, word[1:], board)
            if i + 1 < len(visited):
                print("down")
                ans = ans or navigate(i+1, j, visited, word[1:], board)
            if j - 1 >= 0:
                print("left")
                ans = ans or navigate(i, j-1, visited, word[1:], board)
            if j + 1 < len(visited[0]):
                print("right")
                ans = ans or navigate(i, j+1, visited, word[1:], board)

            visited[i][j] = False
            return ans


    
        rows, cols = len(board), len(board[0])
        
        found = False
        

        for i in range(rows):
            for j in range(cols):
                if word[0] == board[i][j]:
                    visited = [[False] * cols for _ in range(rows)]
                    print(i ,j , visited)
                    b = navigate(i, j, visited, word, board)
                    if b:
                        found = True
                        break

            if found:
                break

        return found