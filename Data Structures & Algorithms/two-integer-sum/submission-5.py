class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        store = {}
        for i, n in enumerate(nums):
            if store and target - n in store:
                return [store[target - n], i]
            else:
                store[n] = i
