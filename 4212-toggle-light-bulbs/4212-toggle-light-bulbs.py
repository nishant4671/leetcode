class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        state = set()
        for b in bulbs:
            if b in state:
                state.remove(b)
            else:
                state.add(b)
        return sorted(list(state))