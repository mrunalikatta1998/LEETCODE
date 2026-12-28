class Solution(object):
    def isAnagram(self, s, t):
        def count_chars(s):
            count={}
            for e in s:
                count[e] = count.get(e,0) + 1
            return count

        return count_chars(s) == count_chars(t)
        
