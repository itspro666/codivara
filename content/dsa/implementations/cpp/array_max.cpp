#include <algorithm>
#include <iostream>
#include <vector>
int main() { std::vector<int> values{8, 3, 11, 5}; std::cout << *std::max_element(values.begin(), values.end()) << '\n'; }
