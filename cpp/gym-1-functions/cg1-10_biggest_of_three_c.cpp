// Biggest of three (C++)  (Gym 1: Functions in two languages)
// Task cg1-10 · write · solved 2026-12-16 · hints used: 0

int maxOfThree(int a, int b, int c) {
    int best = a;
    if(b > best) best = b;
    if(c > best) best = c;
    return best;
}
