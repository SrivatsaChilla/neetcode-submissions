class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        A, B = nums1, nums2
        total = len(nums1) + len(nums2)
        half = total // 2

        if len(B) < len(A):
            A, B = B, A

        l, r = 0, len(A) - 1
        
        while True:
            i = (l + r) // 2
            j = half - i - 2

            # Expand aLeft
            if i >= 0:
                aLeft = A[i]
            else:
                aLeft = float("-infinity")

            # Expand aRight
            if (i + 1) < len(A):
                aRight = A[i + 1]
            else:
                aRight = float("infinity")

            # Expand bLeft
            if j >= 0:
                bLeft = B[j]
            else:
                bLeft = float("-infinity")

            if (j + 1) < len(B):
                bRight = B[j + 1]
            else:
                bRight = float("infinity")

            if aLeft <= bRight and bLeft <= aRight:
                if total % 2:
                    return float(min(aRight, bRight))
                else:
                    return (max(aLeft, bLeft) + min(aRight, bRight)) / 2.0
                    
            elif aLeft > bRight:
                r = i - 1
            else:
                l = i + 1