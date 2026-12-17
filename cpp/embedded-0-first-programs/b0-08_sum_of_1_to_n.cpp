// Sum of 1 to n  (Embedded 0: Your first C++ programs)
// Task b0-08 · write · solved 2026-12-17 · hints used: 0

#include <iostream>
using namespace std;

int main() {
    int n;
    cin >> n;
    int total = 0;
    // loop here
    for(int i=0; i<=n;i++){
        total+=i;
    }
    cout << total << endl;
    return 0;
}
