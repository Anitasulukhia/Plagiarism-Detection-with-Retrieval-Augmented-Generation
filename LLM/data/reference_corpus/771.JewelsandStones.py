
class Solution:
    def numJewelsInStones(self, J: str, S: str) -> int:
        i = len(J) - 1
        count = 0
        while i >= 0:
            if J[i] in S:
                count += S.count(J[i])
            i -= 1
        return count

#Runtime: 32 ms, faster than 29.66% of Python3 online submissions for Jewels and Stones.
#Memory Usage: 13.7 MB, less than 5.39% of Python3 online submissions for Jewels and Stones.
    
class Solution:
    def numJewelsInStones(self, J: str, S: str) -> int:
        count = 0
        for letter in J:
            count += S.count(letter)
        return count
    
#Runtime: 24 ms, faster than 92.03% of Python3 online submissions for Jewels and Stones.
#Memory Usage: 13.5 MB, less than 5.39% of Python3 online submissions for Jewels and Stones.
        
class Solution:
    def numJewelsInStones(self, J: str, S: str) -> int:
        return sum([S.count(letter) for letter in list(J)])
