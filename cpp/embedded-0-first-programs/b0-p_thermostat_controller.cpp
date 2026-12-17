// Thermostat controller  (Embedded 0: Your first C++ programs)
// Task b0-p · project · solved 2026-12-17 · hints used: 0

#include <iostream>
using namespace std;

int main() {
    int s, n;
    cin >> s >> n;
    bool on = false;
    int switches = 0;
    for (int i = 0; i < n; i++) {
        int t;
        cin >> t;
        // decide the new state, count changes, print ON/OFF
        if(t<s-1){
            if(on != true) switches+=1;
            on = true;
                
        }
        if(t>s+1) {
            if(on!=false) switches+=1;
            on = false;
        }
        if(on==true) cout<<"ON"<<"\n";
        if(on==false) cout<<"OFF"<<"\n";
    }
    cout << "switches: " << switches << endl;
    return 0;
}
