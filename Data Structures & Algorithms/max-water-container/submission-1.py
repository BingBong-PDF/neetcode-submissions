class Solution:
    def maxArea(self, heights: List[int]) -> int:
        largest = 0
        l,r = 0, len(heights)-1
        while l<r:
            v = min(heights[l], heights[r]) * (r-l)
            largest = max(largest, v)
            if heights[l] < heights[r]:
                l +=1
            else:
                r-=1
        return largest