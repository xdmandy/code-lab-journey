// FizzBuzz  (Embedded 0: Your first C++ programs)
// Task b0-12 · write · solved 2026-12-17 · hints used: 0

#include <iostream>
using namespace std;

int main() {
    int n;
    cin >> n;
    // loop here
    for(int i=1;i<=n;i++){
        if(i%3==0 && i%5!=0){
            cout << "Fizz"<<"\n";
               }
        else if(i%5==0 && i%3!=0){
            cout <<"Buzz"<<"\n";
            }
        else if(i%5==0 && i%3==0){
            cout <<"FizzBuzz"<<"\n";
             }
        else cout<<i<<"\n";
    }
    return 0;
}
