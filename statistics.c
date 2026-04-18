#include <stdio.h>
#include <stdlib.h>

#define MAX_SIZE 100

int compare(const void *a, const void *b) {
    return (*(int *)a - *(int *)b);
}

double calculate_mean(int arr[], int n) {
    double sum = 0.0;
    for (int i = 0; i < n; i++) {
        sum += arr[i];
    }
    return sum / n;
}

double calculate_median(int arr[], int n) {
    int sorted[MAX_SIZE];
    for (int i = 0; i < n; i++) {
        sorted[i] = arr[i];
    }
    qsort(sorted, n, sizeof(int), compare);

    if (n % 2 == 0) {
        return (sorted[n / 2 - 1] + sorted[n / 2]) / 2.0;
    }
    return sorted[n / 2];
}

void calculate_mode(int arr[], int n) {
    int sorted[MAX_SIZE];
    for (int i = 0; i < n; i++) {
        sorted[i] = arr[i];
    }
    qsort(sorted, n, sizeof(int), compare);

    int values[MAX_SIZE];
    int counts[MAX_SIZE];
    int unique_count = 0;
    int max_count = 0;

    int i = 0;
    while (i < n) {
        int current = sorted[i];
        int count = 0;
        while (i < n && sorted[i] == current) {
            count++;
            i++;
        }
        values[unique_count] = current;
        counts[unique_count] = count;
        if (count > max_count) {
            max_count = count;
        }
        unique_count++;
    }

    printf("Mode: ");
    int first = 1;
    for (int j = 0; j < unique_count; j++) {
        if (counts[j] == max_count) {
            if (!first) {
                printf(", ");
            }
            printf("%d", values[j]);
            first = 0;
        }
    }
    printf(" (appeared %d time(s))\n", max_count);
}

int main() {
    int data[] = {4, 7, 2, 9, 1, 5, 7, 3, 7, 2, 8, 2, 6};
    int n = sizeof(data) / sizeof(data[0]);

    printf("========================================\n");
    printf("  Statistics Calculator (C - Procedural)\n");
    printf("========================================\n\n");

    printf("Input: [");
    for (int i = 0; i < n; i++) {
        printf("%d", data[i]);
        if (i < n - 1) printf(", ");
    }
    printf("]\n");
    printf("Number of elements: %d\n\n", n);

    printf("--- Results ---\n");
    printf("Mean:   %.2f\n", calculate_mean(data, n));
    printf("Median: %.2f\n", calculate_median(data, n));
    calculate_mode(data, n);

    printf("\n========================================\n");

    return 0;
}
