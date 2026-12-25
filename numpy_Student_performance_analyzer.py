import numpy as np

marks = np.array([
    [85, 90, 78],
    [72, 88, 91],
    [95, 89, 93],
    [65, 70, 75],
    [88, 92, 84]
])
total_marks = np.sum(marks, axis=1)
avg_marks = np.round(total_marks / 3)
highest_marks = np.max(avg_marks)
lowest_marks = np.min(avg_marks)
def index_highest(a):
    total_marks2 = np.sum(a, axis=1)
    highest_marks = np.max(total_marks2)
    indices = np.where(total_marks2 == highest_marks)[0]
    return indices
indice_highest = index_highest(marks)
def subject_avg(a):
    subject_marks_total = np.sum(a, axis = 0)
    subject_marks_average = np.round(subject_marks_total / 5)
    return subject_marks_average
subject_avg_marks = subject_avg(marks)
highest_sub_avg = np.where(subject_avg_marks == (np.max(subject_avg_marks)))[0]
marks_incremented = marks + 5
marks_increment_avg = (np.sum(marks_incremented, axis=1)) / 3
avg_above_85 = np.where(avg_marks > 85)
print(avg_above_85)
