// Count the digits  (Embedded 0: Your first C++ programs)
// Task b0-10 · write · solved 2026-12-17 · hints used: 0

int countDigits(int n) {
    if(n==0) return 1;
    int cnt=0;
    while(n>0){
        n=n/10;
        cnt+=1;
    }
    return cnt;
}
