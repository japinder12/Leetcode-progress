class Solution(object):
    def characterReplacement(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        count = [0] * 26
        left = 0
        max_count = 0
        best = 0
        for right, ch in enumerate(s):
            idx = ord(ch) - 65 if 'A' <= ch <= 'Z' else ord(ch) - 97
            count[idx] += 1
            if count[idx] > max_count:
                max_count = count[idx]
            # shrink if more than k replacements needed
            while (right - left + 1) - max_count > k:
                lidx = ord(s[left]) - 65 if 'A' <= s[left] <= 'Z' else ord(s[left]) - 97
                count[lidx] -= 1
                left += 1
            # update best length
            window_len = right - left + 1
            if window_len > best:
                best = window_len
        return best

