class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        res = []
        adj = defaultdict(list)
        incounts = defaultdict(int)
        letters = set(c for w in words for c in w)
        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i+1]
            for a,b in zip(w1, w2):
                if a != b:
                    if a in adj[b]:
                        return ''
                    adj[a].append(b)
                    incounts[b] += 1
                    break
            else:
                if len(w1) > len(w2):
                    return ''
        poppable = [l for l in letters if not incounts[l]]
        while poppable:
            c = poppable.pop()
            res.append(c)
            for c2 in adj[c]:
                incounts[c2] -= 1
                if not incounts[c2]:
                    poppable.append(c2)
        return ''.join(res) if len(res) == len(letters) else ''
                
