#include <iostream>
#include <queue>
int main() { std::queue<int> values; values.push(12); values.push(18); values.push(25); std::cout << values.front() << '\n'; values.pop(); std::cout << values.front() << '\n'; }
