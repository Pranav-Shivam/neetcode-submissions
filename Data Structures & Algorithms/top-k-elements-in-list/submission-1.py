import heapq
class Solution:
    def get_counts(self, nums):
        count = {}
        for num in nums:
            if num in count:
                count[num] = count[num] + 1
            else:
                count[num] = 1
        return count

    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        counts = self.get_counts(nums)

        # freq = []
        # for num in counts:
        #     freq.append((counts[num], num))

        # freq.sort(reverse=True)

        # results = []

        # for i in range(k):
        #     results.append(freq[i][1])
        
        # return results

        heap = []

        for num in counts:
            heapq.heappush(heap, (counts[num], num))
            if len(heap) > k:
                heapq.heappop(heap)
        
        results = []
        for count, num in heap:
            results.append(num)

        return results

