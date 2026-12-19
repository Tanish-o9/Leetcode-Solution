class Solution:
    def partition(self, s: str) -> list[list[str]]:
        result = []
        path = []

        def isPalindrome(string):
            return string == string[::-1]
        
        def backtrack(index):
            if index == len(s):
                result.append(path.copy())
                return

            for i in range(index, len(s)):
                substring = s[index: i + 1]

                if isPalindrome(substring):
                    path.append(substring)
                    backtrack(i + 1)
                    path.pop()

        backtrack(0)

        return result
