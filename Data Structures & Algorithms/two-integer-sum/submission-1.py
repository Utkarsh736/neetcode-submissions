class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        store = {}

        for i,num in enumerate(nums):
            current = target - num

            if current in store:
                return [store[current], i]

            store[num] = i