// Power with a loop  (Embedded 0: Your first C++ programs)
// Task b0-14 · write · solved 2026-12-17 · hints used: 0

int power(int base, int exp) {
    int res=1;
    while(exp>=1){
        res *= base;
        exp--;
    }
    return res;
}
