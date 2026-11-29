import random

class Solution:

    def __init__(self, m: int, n: int):
        self.m = m
        self.n = n
        self.total_cells = m * n
        self.available_cells_count = self.total_cells
        self.mapping = {}

    def flip(self) -> list[int]:
        rand_conceptual_idx = random.randrange(self.available_cells_count)
        
        picked_1d_idx = self.mapping.get(rand_conceptual_idx, rand_conceptual_idx)

        last_conceptual_idx = self.available_cells_count - 1
        last_1d_idx = self.mapping.get(last_conceptual_idx, last_conceptual_idx)

        self.mapping[rand_conceptual_idx] = last_1d_idx
        
        self.available_cells_count -= 1

        row = picked_1d_idx // self.n
        col = picked_1d_idx % self.n
        
        return [row, col]

    def reset(self) -> None:
        self.available_cells_count = self.total_cells
        self.mapping = {}