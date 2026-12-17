// Reverse a number  (Embedded 0: Your first C++ programs)
// Task b0-16 · write · solved 2026-12-17 · hints used: 3

int reverseNumber(int n) {
    int rev = 0;
    int tmp=0;
    // loop here
    while(n>0){
      tmp = n%10;
      rev=rev*10;
      rev= rev+tmp;
      n=n/10;
    }
        
    return rev;
}
