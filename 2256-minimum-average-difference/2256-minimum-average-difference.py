class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        index = -1
        n = len(nums)
        min_value = float('inf')

        prefix = [0] * n
        prefix[0] = nums[0]
        for i in range(1, n):
            prefix[i] = nums[i] + prefix[i-1]

        total = prefix[-1]

        for i in range(n):
            left = prefix[i] // (i + 1) 
            right = 0 if i == n-1 else (total - prefix[i]) // (n - i - 1)

            val = abs(left - right)

            if val == 0:
                return i

            if min_value > val:
                min_value = val
                index = i
        return index

