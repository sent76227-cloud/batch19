let a = Number(prompt("Enter number:"));

let str = String(a);
let mid = str.length / 2;

let first_half = str.slice(0, mid);
let second_half = str.slice(mid);

let sum1 = 0;
let sum2 = 0;

for (let i = 0; i < first_half.length; i++) {
    sum1 = sum1 + Number(first_half[i]);
}

for (let i = 0; i < second_half.length; i++) {
    sum2 = sum2 + Number(second_half[i]);
}

console.log("First Half Sum =", sum1);
console.log("Second Half Sum =", sum2);

if (sum1 == sum2) {
    console.log("Balanced Number");
} else {
    console.log("Unbalanced Number");
}