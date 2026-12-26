class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        arr = []
        for bulb in bulbs:
            if bulb not in arr:
                arr.append(bulb)
            else:
                arr.remove(bulb)

        return sorted(arr)