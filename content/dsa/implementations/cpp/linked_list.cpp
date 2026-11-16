#include <iostream>
struct Node { int value; Node* next; };
int main() { Node a{10, nullptr}, b{20, nullptr}, c{30, nullptr}; a.next = &b; b.next = &c; for (Node* current = &a; current != nullptr; current = current->next) std::cout << current->value << (current->next ? ' ' : '\n'); }
