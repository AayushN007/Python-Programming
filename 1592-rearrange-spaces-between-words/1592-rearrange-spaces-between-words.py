class Solution:
    def reorderSpaces(self, text):
        words = text.split()
        totalSpaces = text.count(' ')
        totalWords = len(words)

        if totalWords == 1:
            return words[0] + ' ' * totalSpaces

        spacesInBetween = totalSpaces // (totalWords - 1)
        spacesAtEnd = totalSpaces % (totalWords - 1)

        return (' ' * spacesInBetween).join(words) + ' ' * spacesAtEnd