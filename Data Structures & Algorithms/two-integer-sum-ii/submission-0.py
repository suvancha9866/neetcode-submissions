class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        indexes = []
        pointerh = len(numbers) - 1
        pointerl = 0
        while target != numbers[pointerl] + numbers[pointerh]:
            if target < numbers[pointerl] + numbers[pointerh]:
                pointerh -= 1
            elif target > numbers[pointerl] + numbers[pointerh]:
                pointerl += 1
        indexes.append(pointerh + 1)
        indexes.append(pointerl + 1)
        return sorted(indexes)
            