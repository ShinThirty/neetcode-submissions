class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if len(digits) == 0:
            return []
        choices = ["", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"]
        path = []
        result = []

        def go(i):
            if i == len(digits):
                result.append("".join(path))
            else:
                for c in choices[int(digits[i])]:
                    path.append(c)
                    go(i + 1)
                    path.pop()
        
        go(0)
        return result