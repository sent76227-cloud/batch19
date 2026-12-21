// 5. Digit Alternating Sum System

// A coding system calculates alternating sum of digits (add, subtract, add...).

// Write a program to:

// Traverse digits from left to right
// Add first digit, subtract second, add third, and so on
// Display final alternating sum
// If result is positive → print Positive Pattern
// Else → print Negative Pattern

// Input:
// 1234

// Output:
// Result = -2
// Negative Pattern

// Input:
// 8642

// Output:
// Result = 8
// Positive Pattern
let N = prompt("Enter Number: ")
let result = 0
for (i = N.length - 1; 0 <= i; i--){
  if (i%2==0){
    result += Number(N[i]) 
  }else{
    result -= Number(N[i])
  }
}
console.log("Result = ",result)
if (result>0){
  console.log("Positive Pattern")
}else{
  console.log("Negative Pattern")
}