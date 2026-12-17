// Is it prime?  (Embedded 0: Your first C++ programs)
// Task b0-11 · write · solved 2026-12-17 · hints used: 3

bool isPrime(int n) {
    if(n==1 || n==0) return false;
    if(n==2) return true;
    for(int i=2; i*i<=n;i++){
        if(n%i==0) return false;
    }
    return true;
}
