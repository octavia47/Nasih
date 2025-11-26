#include <stdio.h>
#include <stdlib.h> 
#include <string.h>
#include <math.h>
#include <stdbool.h>
#include <limits.h>



int main() {
    int a, b;
    scanf("%d %d", &a, &b);
    if (a > b) {
        printf(">");
    } else if (a < b) {
        printf("<");
    } else {
        printf("==");
    }
    return 0;
}           