
// 3.
// Digit Neighbor Sum Analyzer

// A system analyzes the relationship between a digit and its immediate neighbors.

// Write a program to:

// Traverse digits from left to right (ignore first and last digit)
// For each digit, calculate sum of its adjacent digits
// Check if current digit is equal to the sum of its neighbors
// Display such digits
// Count how many such digits exist
// If none found → print No Matching Digit
// Else → print Neighbor Sum Pattern Found

// Input:
// 121314

// Output:
// Matching Digits: 2 3
// Count = 2
// Neighbor Sum Pattern Found



let a = Number(prompt("Enter number:"));
let str = String(a);

let matching = [];
let count = 0;

for (let i = 1; i < str.length - 1; i++) {

    let current = Number(str[i]);
    let left = Number(str[i - 1]);
    let right = Number(str[i + 1]);

    let sum = left + right;

    if (current == sum) {
        matching.push(current);
        count++;
    }
}

if (count > 0) {
    console.log("Matching Digits:", matching.join(" "));
    console.log("Count =", count);
    console.log("Neighbor Sum Pattern Found");
} else {
    console.log("No Matching Digit");
}