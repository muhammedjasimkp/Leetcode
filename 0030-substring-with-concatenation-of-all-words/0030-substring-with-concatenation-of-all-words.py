from collections import Counter
from typing import List


class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        if not s or not words:
            return []

        word_len = len(words[0])
        num_words = len(words)
        total_len = word_len * num_words
        n = len(s)

        if n < total_len:
            return []

        word_count = Counter(words)
        result: List[int] = []

        for offset in range(word_len):
            left = offset
            right = offset
            window: Counter[str] = Counter()
            matched = 0

            while right + word_len <= n:
                word = s[right : right + word_len]
                right += word_len

                if word not in word_count:
                    window.clear()
                    matched = 0
                    left = right
                    continue

                window[word] += 1
                matched += 1

                while window[word] > word_count[word]:
                    left_word = s[left : left + word_len]
                    window[left_word] -= 1
                    matched -= 1
                    left += word_len

                if matched == num_words:
                    result.append(left)
                    left_word = s[left : left + word_len]
                    window[left_word] -= 1
                    matched -= 1
                    left += word_len

        return result