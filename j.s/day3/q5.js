
// 5.
// Tech Number Checker

// A number is called a Tech Number if:

// It has even number of digits
// Split it into two equal halves
// Add both halves
// Square the sum
// If result equals original number → Tech Number

// Write a program to:

// Count digits
// If digits are even, split the number
// Find sum of both halves
// Square the sum
// Display intermediate values
// Check and print result

// Input:
// 2025

// Output:
// First Half = 20
// Second Half = 25
// Sum = 45
// Square = 2025
// Tech Number


let a = Number(prompt("Enter number:"));

let str = String(a);
let digits = str.length;

if (digits % 2 == 0) {

    let mid = digits / 2;

    let first = Number(str.slice(0, mid));
    let second = Number(str.slice(mid));

    let sum = first + second;
    let square = sum * sum;

    console.log("First Half =", first);
    console.log("Second Half =", second);
    console.log("Sum =", sum);
    console.log("Square =", square);

    if (square == a) {
        console.log("Tech Number");
    } else {
        console.log("Not a Tech Number");
    }

} else {
    console.log("Not a Tech Number (Odd number of digits)");
}