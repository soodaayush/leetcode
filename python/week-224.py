# https://leetcode.com/problems/minimum-time-to-complete-trips/

# You are given an array time where time[i] denotes the time taken by the
# ith bus to complete one trip.

# Each bus can make multiple trips successively; that is, the next trip can
# start immediately after completing the current trip. Also, each bus
# operates  independently; that is, the trips of one bus do not influence the
# trips of any other bus.

# You are also given an integer totalTrips, which denotes the number of trips
# all buses should make in total. Return the minimum time required for all
# buses to complete at least totalTrips trips.

# Time Complexity: O(n log(min(time) * totalTrips))
# Space Complexity: O(1)

class Solution:
    def minimumTime(self, time: list[int], totalTrips: int) -> int:
        low = 1
        high = min(time) * totalTrips
        min_time = 0

        while low <= high:
            mid = low + (high - low) // 2
            trips = 0

            for i in time:
                trips += mid // i

            if trips >= totalTrips:
                min_time = mid
                high = mid - 1
            elif trips < totalTrips:
                low = mid + 1

        return min_time

soln = Solution()

time = [2]
totalTrips = 1

print(soln.minimumTime(time, totalTrips))
