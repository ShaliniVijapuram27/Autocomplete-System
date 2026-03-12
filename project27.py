import heapq
from collections import defaultdict

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        self.frequency = 0


class AutocompleteSystem:
    def __init__(self):
        self.root = TrieNode()

    # 🔹 Insert word with frequency
    def insert(self, word, freq=1):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True
        node.frequency += freq

    # 🔹 DFS to collect words from prefix node
    def _dfs(self, node, prefix, results):
        if node.is_end:
            results.append((node.frequency, prefix))

        for char, child in node.children.items():
            self._dfs(child, prefix + char, results)

    # 🔹 Return top-k suggestions
    def get_suggestions(self, prefix, k=3):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return []
            node = node.children[char]

        results = []
        self._dfs(node, prefix, results)

        # Sort by frequency (highest first), then lexicographically
        results.sort(key=lambda x: (-x[0], x[1]))

        return [word for freq, word in results[:k]]

    # 🔹 Real-time update (when user selects a word)
    def select_word(self, word):
        self.insert(word, 1)


# ------------------------------
# 🔹 Example Usage
# ------------------------------
if __name__ == "__main__":
    system = AutocompleteSystem()

    # Insert initial words with frequency
    system.insert("hello", 5)
    system.insert("hell", 3)
    system.insert("heaven", 4)
    system.insert("heavy", 2)

    print("Top suggestions for 'he':")
    print(system.get_suggestions("he", 3))

    # Real-time update (user selects "heavy")
    system.select_word("heavy")

    print("\nAfter selecting 'heavy':")
    print(system.get_suggestions("he", 3))
    