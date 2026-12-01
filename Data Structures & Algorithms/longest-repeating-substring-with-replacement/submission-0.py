class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # condition is that if more than 1 char that isn't head/tail 
        # is in the sliding window, move the window to the right
        # if head & tail same, slide to right
        # if head != tail, keep moving until no. of foreign = k
        # i need a hashset to hold state e.g no. of foreign chars

        max_freq = 0
        max_len = 0
        left = 0
        no_of_replacements = 0
        window = {}

        for right in range(len(s)):
            # add the new character to the window
            if s[right] not in window:
                window[s[right]] = 1
            else:
                window[s[right]] += 1
            # most common character count in the window
            max_freq = max(max_freq, window[s[right]])
            # if replacements needed exceed k, shrink from the left
            while (right - left + 1) - max_freq > k:
                window[s[left]] -= 1
                left += 1
            
            max_len = max(max_len, right - left + 1)
        return max_len
    
            