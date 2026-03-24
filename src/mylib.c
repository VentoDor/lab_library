#include "mylib.h"
#include <string.h>

double process_all(int a, float b, double c, const char* text) {
    if (text == NULL) {
        return -1.0;
    }

    int len = (int)strlen(text);
    return a + b + c + len;
}