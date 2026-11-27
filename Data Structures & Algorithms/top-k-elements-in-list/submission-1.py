class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}
        for ele in nums:
            if ele not in d:
                d[ele] = 0
            d[ele] += 1

        res = []
        for key,value in d.items():
            res.append((key,value))
        
        res = sorted(res, key=lambda x: x[1], reverse=True)
        
        if k < 0:
            return []
        elif k > len(res):
            return res
        
        return [res[i][0] for i in range(k)]