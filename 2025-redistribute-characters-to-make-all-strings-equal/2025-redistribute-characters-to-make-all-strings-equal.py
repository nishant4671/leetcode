from collections import Counter

class Solution:
    def makeEqual(self, words: list[str]) -> bool:
        counts = Counter()
        for word in words:
            counts.update(word)
        n = len(words)
        for count in counts.values():
            if count % n != 0:
                return False
        return True