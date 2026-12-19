// Average of readings  (Embedded 1: Functions, arrays and bits)
// Task b1-04 · write · solved 2026-12-19 · hints used: 0

double average(const int a[], int n) {
    float s = 0;
    for (int i = 0; i < n; i++) s += a[i];
    if(n == 0) return 0;
    return s / n;
}
