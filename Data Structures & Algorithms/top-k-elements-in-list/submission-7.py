class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)
        for num in nums:
            count[num] += 1
        
        frequency = [[] for i in range(len(nums) + 1)]
        for key, value in count.items():
            frequency[value].append(key)

        res = []
        for i in range(len(frequency) - 1, -1, -1):
            for num in frequency[i]:
                res.append(num)
                if len(res) == k:
                    return res
        return res