# Electronic Order Stream Processing

## Overview

This project simulates a simple electronic order streaming system using Python. It generates a stream of customer orders, validates them, removes duplicate orders, calculates the total price for each valid order, and displays the processed results.

The project was created to practice working with **Generators**, **Generator Expressions**, **Dictionaries**, **Sets**, and basic data processing concepts in Python.

---

## How It Works

### 1. Order Stream Generation

The `stream_generator()` function continuously generates random orders.

Each order contains:

* Order ID
* Customer ID
* Product ID
* Quantity
* Price

A counter is used to simulate a business that receives a maximum of **100 orders per day**. Once the limit is reached, the generator stops producing new orders.

---

### 2. Filtering Invalid Orders

A generator expression filters the incoming stream and keeps only valid orders where:

* Price is greater than **0**
* Quantity is greater than **0**

This prevents invalid data from being processed.

---

### 3. Processing Orders

The `process_orders()` function processes every valid order.

For each order it:

* Checks whether the `order_id` has already been processed.
* Skips duplicate orders using a **Set** for fast lookup.
* Calculates the order total (`quantity × price`).
* Adds a new field called `total` to the order.
* Stores the processed order in a list of unique orders.

---

### 4. Displaying Orders

The `show_orders()` function prints all processed and unique orders.

---

### 5. Program Entry Point

The program starts with:

```python
if __name__ == "__main__":
    process_orders()
    show_orders()
```

This ensures that the program runs only when the file is executed directly, while allowing the functions to be imported into other Python files without executing the program automatically.

---

## Python Concepts Used

* Generators (`yield`)
* Generator Expressions
* Dictionaries
* Sets
* Lists
* Loops
* Functions
* Data Validation
* Duplicate Detection
* Basic Data Processing

---

## Future Improvements

* Save processed orders to a CSV file.
* Read orders from an external source.
* Add logging instead of printing messages.
* Split the project into multiple modules.
* Add unit tests.

---

## Author

Ahmed Ibrahim
Aspiring Data Engineer
