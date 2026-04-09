#include<stdio.h>

int fact(int num) {
    int ans = 1;
    for(int j = 1; j <= num; j++) {
        ans *= j;
    }
    return ans;
}

int main() {
    int value = 5;
    printf("%d", fact(value));
    return 0;
}