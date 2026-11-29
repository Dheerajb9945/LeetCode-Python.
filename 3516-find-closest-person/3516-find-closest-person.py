
class Solution:
    def findClosest(self, x, y, z):

        distance1 = abs(x - z)

        distance2 = abs(y - z)

        if distance1 < distance2:
            return 1

        elif distance2 < distance1:
            return 2

        else:
            return 0
