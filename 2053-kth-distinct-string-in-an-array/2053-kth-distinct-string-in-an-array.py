class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        list =  {}
        for i in arr:
            list[i] = list.get(i, 0) + 1

        for i in arr:
            if list[i] == 1:
                k -= 1
                if k == 0:
                    return i

        return ""
                
        