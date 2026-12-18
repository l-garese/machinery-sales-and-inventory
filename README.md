# Machinery Sales and Inventory System

A Python-based application designed to manage machinery sales,
customer orders, component inventory and stock replenishment
through an interactive command-line interface.

Developed as a collaborative academic project for the Programming I
course (2025), as part of a Computer Engineering degree.

## Overview

The system models the operations of a machinery manufacturing and
sales business, where each machine is composed of specific parts
and its availability depends on the current component inventory.

It integrates customer management, order processing, production
cost estimation and inventory control into a single application.

## Key Features

- **Customer management:** registration of individual and corporate
  customers, with differentiated attributes and duplicate detection.
- **Parts management:** registration of components, unit costs,
  available quantities and replenishment batch sizes.
- **Machinery management:** definition of machines based on their
  component requirements, production costs and availability.
- **Order processing:** automatic determination of whether an order
  can be fulfilled or must remain pending.
- **Inventory control:** automatic stock updates when orders
  are fulfilled.
- **Stock replenishment:** batch-based inventory replenishment
  and automatic reevaluation of pending orders.
- **Inventory planning:** calculation of component shortages
  and recommended replenishment quantities.
- **Reporting:** customer listings, order status, machinery
  availability and financial summaries.
- **Input validation:** exception handling and duplicate
  registration prevention.

## Technologies

- Python 3
- Python Standard Library
- Object-Oriented Programming (OOP)
- Command-Line Interface (CLI)

## Technical Concepts

- Classes and objects
- Inheritance
- Object composition and relationships
- Modular code organization
- Custom exceptions and exception handling
- Data validation
- Business logic implementation
- Collection manipulation and data filtering

## System Workflow

```mermaid
flowchart TD
    A[Register Parts] --> B[Define Machinery]
    B --> D[Create Order]
    C[Register Customer] --> D
    D --> E{Sufficient Stock?}
    E -->|Yes| F[Fulfill Order]
    E -->|No| G[Pending Order]
    G --> H[Replenish Inventory]
    H --> E
    F --> I[Update Inventory]
```

## Project Structure

```text
machinery-sales-and-inventory/
├── entities/
│   ├── Cliente.py
│   ├── Maquina.py
│   ├── Pedido.py
│   ├── Pieza.py
│   ├── Reposicion.py
│   ├── Requerimiento.py
│   └── Sistema.py
├── exceptions/
│   ├── ClienteYaExiste.py
│   ├── MaquinaYaExiste.py
│   └── PiezaYaExiste.py
├── main.py
├── .gitignore
└── README.md
```

- `entities/`: domain models and associated business logic.
- `exceptions/`: custom exceptions for duplicate registrations.
- `main.py`: application entry point, interactive menus and
  operational workflows.

## Getting Started

### Requirements

- Python 3.10 or later
- No external dependencies required

### Running the Application

Run the following command from the project root:

```bash
python main.py
```

Alternatively, open the project in your preferred Python IDE
and run `main.py` directly.

The application interface is in Spanish. Data is stored in memory
during execution and is not persisted between sessions.

## Academic Context

This project was developed collaboratively for the Programming I
course in 2025, with a focus on applying object-oriented programming
principles to a real-world business scenario.

The implementation emphasizes domain modeling, modularity,
input validation and the translation of business requirements
into functional software.
