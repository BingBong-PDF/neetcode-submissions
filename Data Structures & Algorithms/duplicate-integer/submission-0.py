class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = []
        for ele in nums:
            if ele in seen:
                return True
            seen.append(ele)
        return False