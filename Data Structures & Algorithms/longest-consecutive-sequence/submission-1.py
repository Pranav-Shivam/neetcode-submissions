class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        best = 0

        num_set = set(nums)

        for num in nums:
            if num - 1 not in num_set:
                length = 1
                current = num

                while current + 1 in num_set:
                    length = length + 1
                    current = current + 1

                best = max(best, length)
        return best
