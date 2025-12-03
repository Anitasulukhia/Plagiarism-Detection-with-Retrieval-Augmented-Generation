from typing import List

class Solution:
    def can_place_flowers(self, beds: List[int], flowers: int) -> bool:
        planted = 0
        # Add buffer zeros on both sides of the list
        beds = [0] + beds + [0]
        empty_seq = 0
        for plot in beds:
            if plot == 0:
                empty_seq += 1
            else:
                empty_seq = 0
            # Able to plant when finding three empty plots in a row (buffers included)
            if empty_seq == 3:
                flowers -= 1
                empty_seq = 1  # Set to 1 to check for further possible plantings
            if flowers == 0:
                break
        return flowers == 0