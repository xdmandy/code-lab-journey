// Sum an array  (Embedded 1: Functions, arrays and bits)
// Task b1-03 · write · solved 2026-12-19 · hints used: 0

int sumArray(const int a[], int n) {
    int sum=0;
    for(int i=0; i<n; i++){
        sum += a[i];
    }
    return sum;
}
