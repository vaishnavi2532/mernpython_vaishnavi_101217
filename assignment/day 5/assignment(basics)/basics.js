


let num = 100;
let name = "Vaishnavi";
let isStudent = true;
let x;
let emptyValue = null;
let person = { name : "rohit", age: 22 };
let colors = ["Red", "Blue", "Green"];

console.log("Q1. Data Types");

console.log(num, typeof num);
console.log(name, typeof name);
console.log(isStudent, typeof isStudent);
console.log(x, typeof x);
console.log(emptyValue, typeof emptyValue);
console.log(person, typeof person);
console.log(colors, typeof colors);



let a = 20;
let b = 10;

console.log("Q2. Basic Operations");

console.log("Addition", a + b);
console.log("Subtraction", a - b);
console.log("Multiplication", a * b);
console.log("Division", a / b);
console.log("Modulus", a % b);



let fullName = "Vaishnavi Suresh Wagh";

console.log("Q3. String Operations");

console.log("Length:", fullName.length);
console.log("Uppercase:", fullName.toUpperCase());
console.log("Lowercase:", fullName.toLowerCase());
console.log("First Character:", fullName[0]);



function greet() {
    console.log("Hello, Welcome to JavaScript!");
}

greet();



function add(a, b) {
    return a + b;
}

console.log("Q5. Addition", add(10, 20));



function isEven(num) {
    if (num % 2 === 0) {
        return true;
    } else {
        return false;
    }
}

console.log("Q6. Is Even", isEven(10));




const square = (num) => {
    return num * num;
};

console.log("Q7. Square", square(5));

function calculateArea(radius = 1) {
    return Math.PI * radius * radius;
}

console.log("Q8. Area", calculateArea());
console.log("Area with radius 5", calculateArea(5));
