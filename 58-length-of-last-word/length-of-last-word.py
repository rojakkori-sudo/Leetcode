class Solution(object):
    def lengthOfLastWord(self, s):
        """
        :type s: str
        :rtype: int
        """
        s = s.split()
        # word = s.strip()

        last_word = s[-1]
        return (len(last_word))

