// Temperature alarm  (Embedded 0: Your first C++ programs)
// Task b0-05 · write · solved 2026-12-17 · hints used: 0

#include <iostream>
using namespace std;

int main() {
    int t;
    cin >> t;
    // decide here
    if(t>30) cout<< "HOT";
    else if(t<10) cout<<"COLD";
    else cout<<"OK";
    return 0;
}
