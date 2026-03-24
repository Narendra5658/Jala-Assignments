// Creating an object to store car details
const car = {
    brand: "Toyota",
    model: "Camry"
};

// Accessing object properties using Dot Notation
// This is the simplest and most commonly used method
console.log("Using Dot Notation:");
console.log("Car Brand:", car.brand);
console.log("Car Model:", car.model);

// Accessing object properties using Bracket Notation
// This method is helpful when property names are dynamic or stored in variables
console.log("\nUsing Bracket Notation:");

let property1 = "brand";
let property2 = "model";

console.log("Car Brand:", car[property1]);
console.log("Car Model:", car[property2]);