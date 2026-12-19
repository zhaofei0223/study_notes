#include <stdio.h>
#include <time.h>

#define LOOP_NUM 100000000

int main() {
    struct timespec start, end;
    struct timespec tmp;
    long diff_ns = 0;
    time_t now;

    // CLOCK_REALTIME_COARSE
    clock_gettime(CLOCK_REALTIME_COARSE, &start);
    // 被测代码
    for (volatile long i = 0; i < LOOP_NUM; i++) {
        clock_gettime(CLOCK_REALTIME_COARSE, &tmp);
    }

    clock_gettime(CLOCK_REALTIME_COARSE, &end);
    diff_ns = (end.tv_sec - start.tv_sec) * 1000000000L 
                   + (end.tv_nsec - start.tv_nsec);
    printf("CLOCK_REALTIME_COARSE\n");
    printf("耗时: %ld 纳秒 (%.3f 毫秒)\n", diff_ns, diff_ns / 1000000.0);


    // CLOCK_MONOTONIC_COARSE
    clock_gettime(CLOCK_REALTIME_COARSE, &start);
    // 被测代码
    for (volatile long i = 0; i < LOOP_NUM; i++) {
        clock_gettime(CLOCK_MONOTONIC_COARSE, &tmp);
    }

    clock_gettime(CLOCK_REALTIME_COARSE, &end);
    diff_ns = (end.tv_sec - start.tv_sec) * 1000000000L 
                   + (end.tv_nsec - start.tv_nsec);
    printf("CLOCK_MONOTONIC_COARSE\n");
    printf("耗时: %ld 纳秒 (%.3f 毫秒)\n", diff_ns, diff_ns / 1000000.0);


    // CLOCK_MONOTONIC
    clock_gettime(CLOCK_REALTIME_COARSE, &start);
    // 被测代码
    for (volatile long i = 0; i < LOOP_NUM; i++) {
        clock_gettime(CLOCK_MONOTONIC, &tmp);
    }

    clock_gettime(CLOCK_REALTIME_COARSE, &end);
    diff_ns = (end.tv_sec - start.tv_sec) * 1000000000L 
                   + (end.tv_nsec - start.tv_nsec);
    printf("CLOCK_MONOTONIC\n");
    printf("耗时: %ld 纳秒 (%.3f 毫秒)\n", diff_ns, diff_ns / 1000000.0);


    // CLOCK_REALTIME
    clock_gettime(CLOCK_REALTIME_COARSE, &start);
    // 被测代码
    for (volatile long i = 0; i < LOOP_NUM; i++) {
        clock_gettime(CLOCK_REALTIME, &tmp);
    }

    clock_gettime(CLOCK_REALTIME_COARSE, &end);
    diff_ns = (end.tv_sec - start.tv_sec) * 1000000000L 
                   + (end.tv_nsec - start.tv_nsec);
    printf("CLOCK_MONOTONIC\n");
    printf("耗时: %ld 纳秒 (%.3f 毫秒)\n", diff_ns, diff_ns / 1000000.0);



    // time(&now);
    clock_gettime(CLOCK_REALTIME_COARSE, &start);
    // 被测代码
    for (volatile long i = 0; i < LOOP_NUM; i++) {
        time(&now);
    }

    clock_gettime(CLOCK_REALTIME_COARSE, &end);
    diff_ns = (end.tv_sec - start.tv_sec) * 1000000000L 
                   + (end.tv_nsec - start.tv_nsec);
    printf("time(&now)\n");
    printf("耗时: %ld 纳秒 (%.3f 毫秒)\n", diff_ns, diff_ns / 1000000.0);


    return 0;
}