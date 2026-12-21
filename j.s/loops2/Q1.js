/*1.Digit Product Analyzer System

A data analytics company studies patterns in numeric transaction IDs to detect hidden behaviors.

For every entered number, the system analyzes relationships between its digits.

Write a program to:

Find the product of every pair of adjacent digits
Display all the products
Find the sum of all these products
Find the smallest product value
If the sum of products is divisible by the total number of digits, print Stable Number
Otherwise print Unstable Number

Use loops wherever required.

Input:
57294

Output:
Products: 35 14 18 36
Sum = 103
Smallest = 14
Unstable Number*/

N = prompt("Enter a number: ")
let products = []
let sum = 0
let smallest

for(let i=0;i<N.length-1;i++){
  let p = (Number(N[i]) * Number(N[i+1]))
  products.push(p)
  sum += p

  if ( p < smallest  || smallest === undefined ){
    smallest = p
  }
}
console.log("products = ",products.join(" "))
console.log("sum = ",sum)
console.log("smallest = ",smallest)

if (sum % N.length === 0){
  console.log("stable number")
}else{
  console.log("Unstable number")
}