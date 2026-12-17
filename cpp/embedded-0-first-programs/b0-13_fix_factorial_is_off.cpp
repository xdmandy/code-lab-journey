// Fix: factorial is off  (Embedded 0: Your first C++ programs)
// Task b0-13 · fix · solved 2026-12-17 · hints used: 0

int factorial(int n) {
    int result = 1;
    for (int i = 1; i <= n; i++) {
        result *= i;
    }
    return result;
}
