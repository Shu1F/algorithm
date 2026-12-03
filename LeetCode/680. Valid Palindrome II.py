class Solution(object):

    def validPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        left = 0
        right = len(s) - 1

        while(right >= left):
            if s[left] != s[right]:
                break
            right -= 1
            left += 1

        if right == left:
            return True
        elif self.reCheckPalidrome(s, right, left + 1) == True: return True

        elif self.reCheckPalidrome(s, right + 1, left) == True: return True

        return False

    def reCheckPalidrome(self, str, right, left):
        while(right >= left):
            if str[left] != str[right]:
                return False
            right -= 1
            left += 1
        return True