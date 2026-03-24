#ifndef MYLIB_H
#define MYLIB_H

#ifdef _WIN32
    #define EXPORT __declspec(dllexport)
#else
    #define EXPORT
#endif

EXPORT double process_all(int a, float b, double c, const char* text);

#endif