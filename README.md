## Q1: NumPy Array Analyzer
Sample 1
Input:
5
4 -2 0 7 10
Output:
Maximum: 10
Minimum: -2
Mean: 3.8
Elements at indices 1, 3, 5, ...: [-2  7]
After adding 5: [ 9  3  5 12 15]
Mean (2 dp): 3.80

Sample 2
Input:
3
1 2 3
Output:
Maximum: 3
Minimum: 1
Mean: 2.0
Elements at indices 1, 3, 5, ...: [2]
After adding 5: [6 7 8]
Mean (2 dp): 2.00

Sample 3
Input:
4
-5 0 5 10
Output:
Maximum: 10
Minimum: -5
Mean: 2.5
Elements at indices 1, 3, 5, ...: [ 0 10]
After adding 5: [0 5 10 15]
Mean (2 dp): 2.50

## Q2: Pandas Filtering and Sorting

Sample 1
Input:
3
Asha 85 90
Ravi 70 80
Meera 50 95
Output:
name  marks  attendance
 Asha     85          90
Ravi     70          80
Total eligible: 2

Sample 2
Input:
2
Kiran 45 90
Divya 80 60
Output:
No Eligible Students

Sample 3
Input:
3
Zara 75 85
Arjun 75 80
Bina 90 95
Output:
name  marks  attendance
 Bina     90          95
Arjun     75          80
 Zara     75          85
Total eligible: 3

## Q3: Missing-Value Cleaning and Group Summary

Sample 1
Input:
5
A 10
B 20
A NA
B 30
A 20
Output:
Missing values filled: 1
A 15.00
B 25.00

Sample 2
Input:
4
X NA
Y 8
X 4
Y NA
Output:
Missing values filled: 2
X 4.00
Y 8.00

Sample 3 (no missing values)
Input:
4
Math 70
Science 80
Math 90
Science 60
Output:
Missing values filled: 0
Math 80.00
Science 70.00

## Q4: Sales Visualization with Matplotlib and Seaborn

Sample 1
Input:
3
North 120.5
South 98
East 150
Output:
Total sales: 368.50
Highest sales label: East 150.00

Sample 2 (tied highest sales)
Input:
4
Alpha 50
Beta 75
Gamma 75
Delta 20
Output:
Total sales: 220.00
Highest sales label: Beta 75.00

Sample 3
Input:
2
Jan 10.25
Feb 30.5
Output:
Total sales: 40.75
Highest sales label: Feb 30.50

## Q5: Student Performance Analytics

Sample 1 (topper tie, all pass)
Input:
3
Asha 80 70 90 95
Ravi 60 90 75 80
Meera 50 85 80 100
Output:
Class average: 74.44
Topper: Asha 80.00
Students passed: 3
Failed students: None

Sample 2 (student fails because of attendance)
Input:
3
Kiran 90 85 88 60
Divya 70 65 75 90
Arjun 55 60 50 95
Output:
Class average: 72.00
Topper: Kiran 87.67
Students passed: 2
Failed students: Kiran

Sample 3 (mixed, one failing mark)
Input:
3
Zara 45 50 60 80
Bina 35 90 85 90
Nikhil 70 70 70 85
Output:
Class average: 65.56
Topper: Nikhil 70.00
Students passed: 2
Failed students: Bina


