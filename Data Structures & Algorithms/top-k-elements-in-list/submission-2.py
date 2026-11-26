class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for i in nums:
            if i in freq.keys():
                freq[i] += 1
            else:
                freq[i] = 1
        freq = dict(sorted(freq.items(),key=lambda item: item[1]))
        elements = list(freq.keys())
        res = []
        while k != 0:
            res.append(elements[-k])
            k -= 1
        return res