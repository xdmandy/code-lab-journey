// Scale an array in place  (Embedded 1: Functions, arrays and bits)
// Task b1-06 · write · solved 2026-12-19 · hints used: 3

void scale(int a[], int n, int factor) {
    for (int i=0;i<n;i++){
        a[i] = a[i]*factor;
    }
}
