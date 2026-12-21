// 1. Adjacent Digit Difference Analyzer

// A system analyzes differences between consecutive digits in a number.

// Write a program to:

// Find the difference between every pair of adjacent digits
// Display all differences
// Count how many differences are even
// Find the largest difference
// If all differences are same → print Uniform Difference
// Else → print Non-Uniform Pattern

// Input:
// 84261

// Output:
// Differences: 4 2 4 5
// Even Differences Count = 3
// Max Difference = 5
// Non-Uniform Pattern


a = Number(prompt("enter number"))
diff = []
previou  = -1
even_digit = 0
max = -1
if (Number.isInteger(a) && a > 0)
    while (a > 0 ){
        digt = a%10
        if (max < digt){
            max = digt
        }
        if (previou !=-1){
            different = Math.abs(digt - previou)
            diff.push(different)
        }
        previou = digt

        if (digt%2==0){
            even_digit = even_digit+1
        }
        a = Math.floor(a / 10)
        
    
    }
else{
    console.log("Please enter a valid positvie number: ")
}
console.log(diff)
 console.log(even_digit)
 console.log(`max digit is ${max}`)
 same = diff[0]
for(i=1;i<=length(diff);i++) {
    check = true
    if (same != diff[i]){
        check = false
        break
    }

}
if (check == false){
    console.log("non uniform")

}
else{
    console.log("Uniform")
}