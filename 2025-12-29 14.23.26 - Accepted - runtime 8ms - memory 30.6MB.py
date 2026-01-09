class Solution:
    def addRungs(self, rungs: List[int], dist: int) -> int:
        count = 0
        prev = 0
        for rung in rungs:
            gap = rung - prev
            if gap > dist:
                count += (gap - 1) // dist
            prev = rung
        return count