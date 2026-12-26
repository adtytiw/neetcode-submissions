class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
    
        hashmap = {}

        for num in nums:
            hashmap[num] = 1 + hashmap.get(num, 0)

        arr = []
        for n, cnt in hashmap.items():
            arr.append([n,cnt])
        arr.sort()

        res = []
        while len(res) < k:
            res.append(arr.pop()[0])

        return res