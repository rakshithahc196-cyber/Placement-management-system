#include <stdio.h>

struct Student {
    char name[50];
    float cgpa;
};

int main() {
    struct Student students[5] = {
        {"Ravi Kumar", 8.5},
        {"Priya Sharma", 7.8},
        {"Amit Verma", 6.9},
        {"Sneha Reddy", 9.1},
        {"Karan Singh", 7.2}
    };

    float minCgpa;
    printf("Enter minimum eligibility CGPA: ");
    scanf("%f", &minCgpa);

    printf("\nEligible Students:\n");
    printf("-------------------\n");

    int count = 0;
    for (int i = 0; i < 5; i++) {
        if (students[i].cgpa >= minCgpa) {
            printf("%s (CGPA: %.1f)\n", students[i].name, students[i].cgpa);
            count++;
        }
    }

    if (count == 0) {
        printf("No students meet this criteria.\n");
    }

    return 0;
}
