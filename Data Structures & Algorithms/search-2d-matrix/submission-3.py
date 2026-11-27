class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        def b_search(lst):
            l,r = 0,len(lst)-1
            while l<=r:
                mid = l + (r-l)//2
                if lst[mid] == target:
                    return True
                elif lst[mid] > target:
                    r = mid - 1
                else:
                    l = mid + 1
            return False
        
        for row in matrix:
            if row[-1] >= target:
                return b_search(row)
        return False