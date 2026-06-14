#Merge Sort Practical

# MERGESORT(A)
# if size(A) ≤ 1 then
# return A
# mid ← size(A) / 2
# left ← first half of A
# right ← second half of A
# left ← MERGESORT(left)
# right ← MERGESORT(right)
# return MERGE(left, right)

# MERGE(left, right)
# result ← empty list
# while left and right not empty
# if left[0] ≤ right[0]
# append left[0] to result
# remove left[0]
# else
# append right[0] to result
# remove right[0]
# append remaining elements
# return result