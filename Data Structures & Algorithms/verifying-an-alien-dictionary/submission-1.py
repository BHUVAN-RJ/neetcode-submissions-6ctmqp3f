'''
1. words are alraedy sorted and I need to check if they are crt or wrong - > so I think brute force we check literally letter by letter 

'''


class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:

        orderIdx = {c : idx for idx, c in enumerate(order)}
        
        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]
            print(w1, w2)

            for j in range(len(w1)):
                if j == len(w2):
                    return False
                
                if w1[j] != w2[j]:
                    if orderIdx[w1[j]] <= orderIdx[w2[j]]:
                        print(w1[j], w2[j], orderIdx[w1[j]], orderIdx[w2[j]])
                        break
                    else:
                        return False
        return True
        