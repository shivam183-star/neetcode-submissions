class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        ans = set()

        for i, word in enumerate(words):
            for j in range(len(words)):
                if i != j and word in words[j]:
                    ans.add(word)
        
        return list(ans)