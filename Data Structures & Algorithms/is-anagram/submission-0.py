from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!= len(t):
             return False
        hashmap = {}
        hash2 = {}
        for char in s:
            hashmap[char] = hashmap.get(char,0)+1
        for j in t:
            hash2[char] = hash2.get(j,0)+1
        return Counter(s) == Counter(t)