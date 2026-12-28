class Solution:
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:
        ans = [0]*(n+1)
        for i,j,k in bookings:
            ans[i]+=k
            if j+1<=n:
                ans[j+1]-=k
        for i in range(1,n+1):
            ans[i]+=ans[i-1]
        return ans[1:]


        