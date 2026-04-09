#include<stdio.h>

int factorial(int n) {
    int result = 1;
    for(int i = 1; i <= n; i++) {
        result = result * i;
    }
    return result;
}

int main() {
    int x = 5;
    printf("%d", factorial(x));
    return 0;
}