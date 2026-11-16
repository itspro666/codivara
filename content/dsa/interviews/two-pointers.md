<!-- status: DRAFT | topic: two-pointers -->

# Why does the two-pointer pair-sum algorithm require sorted input?

**Status:** DRAFT

## Short answer

Sorted order proves whether the current left or right endpoint can be discarded after comparing the sum to the target.

## Detailed discussion

For a sorted array and target S, initialize left at the beginning and right at the end. If a[left]+a[right] is too small, moving right leftward cannot help because it only makes the sum smaller; therefore left must advance. If the sum is too large, moving left rightward cannot help because it only makes the sum larger; therefore right must retreat. This monotonic argument is the correctness proof and depends on sorted order.

The scan is O(n) time and O(1) extra space. For an unsorted array, a hash set/map can find a complement in expected O(n) time with O(n) extra space. If original indices are required after sorting, preserve each value's original index or choose the hash-based approach. Be explicit about whether the same element may be used twice and whether duplicate values are allowed.

**Common mistake:** Moving an endpoint without explaining why all skipped pairs are impossible, or using the same proof on unsorted data.


## Follow-up prompts

How would you solve the unsorted version? What changes if original indices must be returned?
