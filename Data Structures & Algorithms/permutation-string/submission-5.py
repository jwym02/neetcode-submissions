class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        char_set = set(s1)
        window = {}
        left = 0

        s1_count = {}
        for char in s1:
            s1_count[char] = s1_count.get(char, 0) + 1

        for right in range(len(s2)):
            if s2[right] not in window:
                window[s2[right]] = 1
            else:
                window[s2[right]] += 1

            while right - left + 1 > len(s1):
                window[s2[left]] -= 1
                if window[s2[left]] == 0:
                    del window[s2[left]]
                left += 1

            if window == s1_count:
                return True
        return False