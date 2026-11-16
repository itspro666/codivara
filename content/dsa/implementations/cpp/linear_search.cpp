#include <iostream>
#include <vector>
int main() { std::vector<int> values{4, 8, 2, 9, 5}; int target = 9, answer = -1; for (int i = 0; i < static_cast<int>(values.size()); ++i) if (values[i] == target) { answer = i; break; } std::cout << answer << '\n'; }
