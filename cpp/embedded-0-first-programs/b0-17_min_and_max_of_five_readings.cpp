// Min and max of five readings  (Embedded 0: Your first C++ programs)
// Task b0-17 · write · solved 2026-12-17 · hints used: 0

#include <iostream>
using namespace std;

int main() {
    int r[5];
    for (int i = 0; i < 5; i++) {
        cin >> r[i];
    }
    // find min and max
    int max=0;
    int min=999;
    for(int i=0;i<4;i++){
        if(r[i]>max) max=r[i];
        if(r[i]<min) min=r[i];
    
    }
    cout << min<< " "<< max;
    
    return 0;
}
