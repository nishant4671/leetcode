class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        bulls = 0
        cows = 0
        
        # Use lists of size 10 for frequency counts of digits '0' through '9'.
        # Index 'i' in the list corresponds to digit 'i'.
        secret_counts = [0] * 10
        guess_counts = [0] * 10
        
        n = len(secret)
        
        # First pass: Identify bulls and populate frequency counts for non-bull digits.
        for i in range(n):
            if secret[i] == guess[i]:
                bulls += 1
            else:
                # If characters are not bulls, add them to their respective frequency maps.
                # int(digit_char) converts '0' to 0, '1' to 1, etc.
                secret_counts[int(secret[i])] += 1
                guess_counts[int(guess[i])] += 1
        
        # Second pass: Calculate cows from the non-bull digits.
        # A digit can be a cow if it exists in both the remaining secret_counts
        # and guess_counts. The number of such cows for a specific digit
        # is the minimum of its occurrences in both remaining sets.
        for i in range(10): # Iterate through possible digits 0-9
            cows += min(secret_counts[i], guess_counts[i])
            
        return f"{bulls}A{cows}B"