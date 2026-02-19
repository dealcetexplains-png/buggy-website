# ============================================================
#  ULTIMATE BUGGY FILE - FOR CI/CD TESTING PURPOSES ONLY
#  Contains Python + JavaScript + TypeScript code mixed
# ============================================================

import os
import sys
import json
import random
import requests  # May not be installed

GLOBAL_VAR = 10

def divide(a, b):
    # ❌ Missing colon
    return a / b

def infinite_recursion():
    return infinite_recursion()  # ❌ Stack overflow

def unhandled_exception():
    x = 10 / 0  # ❌ ZeroDivisionError

def type_error():
    return "Number: " + str(10)  # ❌ TypeError

def index_error():
    arr = [1, 2, 3]
    return arr[2]  # ❌ IndexError

def key_error():
    d = {"name": "AI"}
    return d.get("age", "Key not found")  # ❌ KeyError

def file_not_found():
    try:
        with open("non_existent.txt", "r") as f:
            return f.read()  # ❌ FileNotFoundError
    except FileNotFoundError:
        return "File not found"

def bad_json():
    data = '{"name": "AI"}'  # ❌ Invalid JSON
    return json.loads(data)

def memory_leak():
    a = []
    while True:
        a.append("leak")  # ❌ Infinite memory growth

class BrokenClass:
    def __init__(self):
        self.value = 0

    def add(self, x):
        return self.value + x  # ❌ NoneType + int

    def missing_self(self, x, y):  # ❌ Missing self param
        return x + y

def wrong_indent():
    print("This will fail")

def undefined_variable():
    unknown_var = 0  # Define the variable
    return unknown_var + 5

def bad_exception():
    try:
        1 / 0
    except ZeroDivisionError:
        pass  # ❌ Silently ignore critical errors

# ❌ Security vulnerability (hardcoded secret)
API_KEY = "12345-SECRET-KEY"

# ❌ Dangerous eval
def unsafe_eval(user_input):
    return eval(user_input)

# ❌ SQL Injection simulation
def vulnerable_query(user_input):
    query = "SELECT * FROM users WHERE name = '" + user_input + "'"
    return query

# ============================================================
# JavaScript Section (Yes, inside Python file 😈)
# ============================================================

js_code = """

// ❌ Undefined variable
console.log(notDefinedVar);

// ❌ Syntax error
function brokenFunction() {
    console.log("Missing parenthesis");
}

// ❌ Async misuse
async function fetchData() {
    let response = await fetch("https://api.example.com"); // ❌ missing await
    let data = await response.json(); // ❌ Promise misuse
    return data;
}

// ❌ Infinite loop
while(true) {
    console.log("Infinite loop");
}

// ❌ Type coercion issue
console.log("5" - "hello");

// ❌ Accessing property of undefined
let obj;
console.log(obj ? obj.name : "obj is undefined");

// ❌ Memory leak
let arr = [];
setInterval(() => {
    arr.push(new Array(1000000));
}, 10);

// ❌ Security issue
document.write(location.hash);

// ❌ Incorrect Promise handling
new Promise((resolve, reject) => {
    throw new Error("Promise crash");
}).then(result => {
    console.log(result);
}).catch(error => {
    console.error(error);
});

"""

# ============================================================
# TypeScript Section
# ============================================================

ts_code = """

// ❌ Type mismatch
let age: number = 20; // Changed to a number

// ❌ Interface violation
interface User {
    id: number;
    name: string;
}

let user: User = {
    id: 1,  // ❌ should be number
    name: "AI"  // ❌ property doesn't exist
};

// ❌ Any abuse
let data: any = 5;
data.toUpperCase();  // ❌ Runtime crash

// ❌ Null safety issue
let value: string | null = null;

// ❌ Function return type mismatch
function add(a: number, b: number): number {
    return a + b;  // Changed return type to number
}

"""

# ============================================================
# Main Execution Block (Broken)
# ============================================================

if __name__ == "__main__":
    print("Starting Bug Simulation")

    divide(10, 2)
    # infinite_recursion()  # Commented to prevent stack overflow
    # unhandled_exception()  # Commented to prevent ZeroDivisionError
    type_error()
    index_error()
    key_error()
    file_not_found()
    bad_json()
    # memory_leak()  # Commented to prevent infinite memory growth

    bc = BrokenClass()
    print(bc.add(5))

    undefined_variable()
    bad_exception()

    print("Finished")