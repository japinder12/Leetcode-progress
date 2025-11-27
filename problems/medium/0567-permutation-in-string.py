class Solution(object):
    def checkInclusion(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        n, m = len(s1), len(s2)
        if n > m:
            return False
        need = [0] * 26
        have = [0] * 26
        for ch in s1:
            need[ord(ch) - 97] += 1
        for i in range(n):
            have[ord(s2[i]) - 97] += 1
        matches = 0
        for i in range(26):
            if need[i] == have[i]:
                matches += 1
        if matches == 26:
            return True
        for i in range(n, m):
            add = ord(s2[i]) - 97
            rem = ord(s2[i - n]) - 97
            if have[add] == need[add]:
                matches -= 1
            have[add] += 1
            if have[add] == need[add]:
                matches += 1

            if have[rem] == need[rem]:
                matches -= 1
            have[rem] -= 1
            if have[rem] == need[rem]:
                matches += 1

            if matches == 26:
                return True
        return False

