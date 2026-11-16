#include <iostream>
#include <vector>
int main() { std::vector<int> a{2, 4, 7, 9, 12, 16, 21}; int target = 16, low = 0, high = static_cast<int>(a.size()); while (low < high) { int mid = low + (high - low) / 2; if (a[mid] < target) low = mid + 1; else high = mid; } std::cout << (low < static_cast<int>(a.size()) && a[low] == target ? low : -1) << '\n'; }
