class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len (t):
            return False
        
        s_char_to_freq = {}
        t_char_to_freq = {}

        for i in range(len(s)):
            if s[i] not in s_char_to_freq:
                s_char_to_freq[s[i]] = 1
            else:
                s_char_to_freq[s[i]] += 1
            if t[i] not in t_char_to_freq:
                t_char_to_freq[t[i]] = 1
            else:
                t_char_to_freq[t[i]] += 1
        
        return s_char_to_freq == t_char_to_freq