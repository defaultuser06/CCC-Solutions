# import hashlib

class DuplicateFinder:
    # _set = set()
    _dict = dict()
    def ExistsPlace(self,item) -> bool:
        # See if an item is in, return false if already, return true and marks it as taken if it doesn't
        slen = len(self._dict)
        self._dict[hash(item)] = None
        return slen<len(self._dict)

needle = input()
haystack = input()

needlecomposition = {}
for i in needle:
    if needlecomposition.get(i) == None:
        needlecomposition[i] = 1
    else:
        needlecomposition[i]+=1
    
lettercnt = {}

for ltr in haystack[:len(needle)]:
    if lettercnt.get(ltr) == None:
        lettercnt[ltr] = 1
    else:
        lettercnt[ltr]+=1

matches = 0

taken = DuplicateFinder()

for idx, ltr in enumerate(haystack[len(needle):], len(needle)):
    prev = haystack[idx-len(needle)]
    if lettercnt == needlecomposition: # a permutation
        if taken.ExistsPlace(haystack[idx-len(needle):idx]):
            matches+=1
    lettercnt[prev]-=1
    if lettercnt[prev] == 0:
        del lettercnt[prev]
    if lettercnt.get(ltr) == None:
        lettercnt[ltr] = 1
    else:
        lettercnt[ltr]+=1

if lettercnt == needlecomposition:  # a permutation at the end
    if taken.ExistsPlace(haystack[len(haystack)-len(needle):]):
        matches += 1

print(matches)