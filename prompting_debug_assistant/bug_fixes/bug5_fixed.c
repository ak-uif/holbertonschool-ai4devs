#include <stdio.h>
#include <string.h>

int main(void)
{
    char first[] = "Python";
    char second[] = "Python";

    if (strcmp(first, second) == 0) {
        printf("Strings are equal\n");
    } else {
        printf("Strings are different\n");
    }

    return 0;
}
