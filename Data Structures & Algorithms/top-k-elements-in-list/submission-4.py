#instead of this solution, use bucket sort
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        counts = dict()
        for n in nums:
            if n not in counts:
                counts[n] = 1
            else:   
                counts[n] += 1

                 
        sorted_counts = {k: v for k, v in sorted(counts.items(), key=lambda item: item[1], reverse = True)}

        count = 0
        corrects = []

        for key in sorted_counts.keys():
            if count < k:
                corrects.append(key)
                count += 1
            else:
                break
        return corrects



#    class Solution:
#     def topKFrequent(self, nums: List[int], k: int) -> List[int]:
#         counts = {}
#         for n in nums:
#             counts[n] = counts.get(n, 0) + 1

#         sorted_items = sorted(counts.items(), key=lambda item: item[1], reverse=True)
#         return [num for num, freq in sorted_items[:k]]    




