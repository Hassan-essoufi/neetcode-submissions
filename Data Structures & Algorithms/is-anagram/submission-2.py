from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        t = Counter(t)
        s = Counter(s)
        if len(s) != len(t):
            return False
        for key in t:
            if t[key] != s[key]:
                return False
        return True
        
        