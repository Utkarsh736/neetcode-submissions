from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        result = [elem for elem,_ in freq.most_common(k)]

        return result

        