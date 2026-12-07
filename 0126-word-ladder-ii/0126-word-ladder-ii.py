from collections import defaultdict, deque

class Solution:
    def findLadders(self, beginWord: str, endWord: str,
                    wordList: list[str]) -> list[list[str]]:

        wordset = set(wordList)

        if endWord not in wordset:
            return []

        wordset.discard(beginWord)

        parents = defaultdict(list)
        queue = deque([beginWord])
        found = False

        while queue and not found:

            level_size = len(queue)
            used = set()

            for _ in range(level_size):

                word = queue.popleft()

                for i in range(len(word)):

                    for ch in 'abcdefghijklmnopqrstuvwxyz':

                        new_word = word[:i] + ch + word[i+1:]

                        if new_word in wordset:

                            parents[new_word].append(word)

                            if new_word not in used:
                                used.add(new_word)
                                queue.append(new_word)

                            if new_word == endWord:
                                found = True

            wordset -= used

        if not found:
            return []

        result = []
        path = [endWord]

        def dfs(word):

            if word == beginWord:
                result.append(path[::-1])
                return

            for parent in parents[word]:
                path.append(parent)
                dfs(parent)
                path.pop()

        dfs(endWord)

        return result