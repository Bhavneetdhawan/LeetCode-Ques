class Solution(object):
    def slidingPuzzle(self, board):
        """
        :type board: List[List[int]]
        :rtype: int
        """
        from collections import deque

        start = ''.join(str(num) for row in board for num in row)
        target = "123450"

        moves = [
            [1, 3],       # 0
            [0, 2, 4],    # 1
            [1, 5],       # 2
            [0, 4],       # 3
            [1, 3, 5],    # 4
            [2, 4]        # 5
        ]

        queue = deque([(start, 0)])
        visited = {start}

        while queue:
            state, steps = queue.popleft()

            if state == target:
                return steps

            zero = state.index('0')

            for next_pos in moves[zero]:
                new_state = list(state)

                new_state[zero], new_state[next_pos] = (
                    new_state[next_pos], new_state[zero]
                )

                new_state = ''.join(new_state)

                if new_state not in visited:
                    visited.add(new_state)
                    queue.append((new_state, steps + 1))

        return -1