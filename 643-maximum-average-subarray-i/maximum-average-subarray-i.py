class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        sum1=0
        for i in range(k):
            sum1+=nums[i]
        window = sum1
        best=sum1
        for i in range(len(nums)-k):
            window = window+nums[i+k]-nums[i]
            if window>best:
                best=window
        return best/k