
class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        count = 0
        flowerbed = [0] + flowerbed + [0]
        for x in flowerbed:
            if x == 0:
                count += 1
            else: 
                count = 0
            if count == 3:
                n -= 1
                count = 1
            if not n:
                break
        return not n
