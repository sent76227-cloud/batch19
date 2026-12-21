/*4.1. Digit Gap Consistency Checker
A number analysis system checks whether the gap between digits follows a consistent pattern.
Write a program to:
Find the absolute difference between first two digits
Compare this difference with all next adjacent digit differences
If any difference is not equal to the first difference, stop using break
Display:
- Initial gap
- Whether all gaps are same or not

Input:
8642
Output:
Initial Gap = 2
Consistent Pattern

Input:
97531
Output:
Initial Gap = 2
Consistent Pattern

Input:
5321
Output:
Initial Gap = 2
Pattern Break Detected*/

let N = prompt("Enter Number: ")
let gap = Math.abs(N[0] - N[1])
let count = 0

for (i = 0;i < N.length-1;i++){
  if (Math.abs(N[i]-N[i+1]) == gap){
    count = i + 1
  }else{
    break
  }
}
console.log("Initial Gap = ",gap)
if (N.length - 1 == count){
  console.log("Consistent Pattern")
}else{
  console.log("Pattern Break Detected")
}