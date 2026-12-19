class Solution(object):
    def isIsomorphic(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        if len(s) != len(t):
            return Flase
        for i in range(len(s)):
            if s.find(s[i]) != t.find(t[i]):
                return False
        return True