// Fix: the alarm always rings  (Embedded 0: Your first C++ programs)
// Task b0-06 · fix · solved 2026-12-17 · hints used: 0

#include <iostream>
using namespace std;

int main() {
    int sensor;
    cin >> sensor;
    if (sensor == 1) {
        cout << "ALARM" << endl;
    } else {
        cout << "quiet" << endl;
    }
    return 0;
}
