// Count low-battery readings  (Embedded 1: Functions, arrays and bits)
// Task b1-05 · write · solved 2026-12-19 · hints used: 0

int countBelow(const int a[], int n, int limit) {
    int cnt=0;
    
    for(int i=0; i<n; i++){
        if(a[i] < limit) cnt+=1;
        else continue;
    }
    
    return cnt;
}
