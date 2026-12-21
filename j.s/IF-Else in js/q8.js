
// 8. A warehouse management system needs to identify the highest stock level among six different storage units to prioritize dispatch.
//  The system should take the quantity of items stored in six units as input. It should compare all six values using nested conditions
//  and determine which unit has the maximum stock. Display the highest stock value among all six units.

// Input:
// Unit1 = 120
// Unit2 = 450
// Unit3 = 300
// Unit4 = 275
// Unit5 = 500
// Unit6 = 390

// Output:
// Highest Stock = 500


unit1 = Number(prompt("Enter unit1"));
unit2 = Number(prompt("Enter unit2"));
unit3 = Number(prompt("Enter unit3"));
unit4 = Number(prompt("Enter unit4"));
unit5 = Number(prompt("Enter unit5"));
unit6 = Number(prompt("Enter unit6"));

let max = unit1;

if (max < unit2) {
    max = unit2;
}
if (max < unit3) {
    max = unit3;
}
if (max < unit4) {
    max = unit4;
}
if (max < unit5) {
    max = unit5;
}
if (max < unit6) {
    max = unit6;
}

console.log(`Highest Stock = ${max}`);

