class Solution:
    def findLongestUniqueSubstring(self, text: str) -> int:
        start = 0
        end = 1
        max_length = 0
        n = len(text)
        if n < 2:
            return n
        text += text[-1]
        while end <= n:
            window = text[start:end]
            if len(set(window)) < len(window):
                start += 1
            max_length = max(max_length, len(window))
            end += 1
        return max_length