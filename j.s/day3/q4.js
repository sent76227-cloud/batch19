
// 4.Digit Gap Analyzer

// A system analyzes the gap between consecutive digits.

// Write a program to:

// Traverse digits from left to right
// Find the absolute difference between current digit and next digit
// Display each difference
// Count how many differences are greater than 2
// Find the maximum difference
// If all differences ≤ 2 → print Smooth Number
// Else → print Irregular Pattern

// Input:
// 86421

// Output:
// Differences: 2 2 2 1
// Count (>2) = 0
// Max Difference = 2
// Smooth Number





let a = Number(prompt("Enter number:"));
let str = String(a);

let differences = [];
let count = 0;
let max = 0;

for (let i = 0; i < str.length - 1; i++) {

    let current = Number(str[i]);
    let next = Number(str[i + 1]);

    let diff = Math.abs(current - next);

    differences.push(diff);

    if (diff > 2) {
        count++;
    }

    if (diff > max) {
        max = diff;
    }
}

console.log("Differences:", differences.join(" "));
console.log("Count (>2) =", count);
console.log("Max Difference =", max);

if (count == 0) {
    console.log("Smooth Number");
} else {
    console.log("Irregular Pattern");
}