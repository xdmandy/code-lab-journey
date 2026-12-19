// Fix: swap does nothing  (Embedded 1: Functions, arrays and bits)
// Task b1-02 · fix · solved 2026-12-19 · hints used: 0

void swapValues(int& a, int& b) {
    int tmp = a;
    a = b;
    b = tmp;
}
