class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # {key: res_idx} - key is the counter itself
        list_of_dict = {}
        res = []
        idx = 0
        for word in strs:
            curr_w_ctr = tuple(sorted(Counter(word).items()))
            if curr_w_ctr not in list_of_dict:
                list_of_dict[curr_w_ctr] = idx
                res.append([word])
                idx += 1
            else:
                res[list_of_dict[curr_w_ctr]].append(word)
        return res