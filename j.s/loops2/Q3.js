// 3.
// Zero Detection & Early Termination System
// A financial system scans transaction IDs digit by digit. If a digit '0' is found, the system immediately stops processing further digits for security reasons.
// Write a program to:
// Traverse each digit of the number from right to left
// Display each digit processed before encountering 0
// Stop the loop immediately when 0 is found using break
// Count how many digits were processed before termination
// If no zero is found, print No Zero Found

// Use loops and break wherever required.
// Input:
// 572049

// Output:
// Digits Processed: 9 4
// Count = 2
// Zero Found - Process Stopped

// Input:
// 56789

// Output:
// Digits Processed: 9 8 7 6 5
// Count = 5
// No Zero Found

let N = prompt("Enter number : ")
let digits = []
let count = 0
x = 1

for (i = N.length-1; 0 <= i; i-- ){
  if (N[i] == 0){
    x = 0
    break
  }else{
    digits.push(N[i])
    count++
  }
}
console.log("Digits processed: ",digits.join(" "))
console.log("count = ",count)
if (x === 1){
  console.log("No Zero Found")
}else{
  console.log("Zero Found - Process Stopped")
}