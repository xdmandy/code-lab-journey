// Sum of digits  (Embedded 0: Your first C++ programs)
// Task b0-18 · write · solved 2026-12-17 · hints used: 0

int sumDigits(int n) {
    int sum=0;
    
    while(n>0){
     sum+=n%10;
     n=n/10;
    
    }
    return sum;
}
