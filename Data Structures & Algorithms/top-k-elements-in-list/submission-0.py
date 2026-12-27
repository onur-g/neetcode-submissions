from collections import defaultdict
import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        # freq = {}
        for x in nums:
            # if x not in freq:
            #     freq[x] = 0
            freq[x] += 1

        return heapq.nlargest(k, freq, key=freq.get)