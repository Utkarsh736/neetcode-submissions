from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(set(s))!=len(set(t)) or (set(s)!=set(t)): return False

        if (Counter(s)==Counter(t)): return True

        else: return False


            
        