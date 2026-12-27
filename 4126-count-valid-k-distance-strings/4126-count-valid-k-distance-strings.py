class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        MOD = 10 ** 9 + 7
        return (((26 ** k) % MOD)* (25 ** (n-k) % MOD)) % MOD