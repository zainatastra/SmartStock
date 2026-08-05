# SmartStock

SmartStock is a desktop-based Inventory and Sales Management System developed using Python, Tkinter, MySQL, and Git.

The system manages products, categories, suppliers, customers, stock transactions, sales invoices, reports, users, and role-based permissions.

## Student Information

- Name: Zain Ul Abideen
- Roll Number: FA21-BSSE-177
- Project: SmartStock – Inventory and Sales Management System

## Features

### Authentication

- Secure username and password login
- Password hashing using bcrypt
- Active and inactive user accounts
- Admin and cashier roles

### Category Management

- Add categories
- Update categories
- Delete categories
- View all categories
- Duplicate-name validation

### Supplier Management

- Add suppliers
- Update suppliers
- Delete suppliers
- Activate or deactivate suppliers
- Email validation
- Supplier contact information

### Customer Management

- Add customers
- Update customers
- Delete customers
- Activate or deactivate customers
- Email and contact information validation

### Product Management

- Add products
- Update products
- Delete products
- Assign categories and suppliers
- Unique SKU support
- Purchase and sale prices
- Product quantity and reorder level
- Active and inactive product status

### Stock Management

- Stock In
- Stock Out
- Stock Adjustment
- Supplier selection
- Unit-cost recording
- Reference notes
- Available-stock validation
- Automatic product quantity updates
- Stock transaction history

### Sales and Invoices

- Walk-in and registered customers
- Add multiple products to an invoice
- Quantity validation
- Discount handling
- Payment methods:
  - Cash
  - Card
  - Bank transfer
- Amount-paid tracking
- Automatic stock deduction
- Invoice number generation
- Sales history

### Reports

- Business summary
- Total products
- Total stock units
- Inventory value
- Low-stock product count
- Total sales
- Total revenue
- Total received amount
- Outstanding amount
- Low-stock report
- Stock report
- Sales report

### User Management

- Add users
- Update users
- Delete users
- Change passwords
- Activate or deactivate users
- Admin and cashier roles
- Protection against deleting or deactivating the logged-in user

### Role-Based Permissions

#### Admin

Admins can access:

- Products
- Categories
- Suppliers
- Customers
- Stock Management
- Sales and Invoices
- Reports
- User Management

#### Cashier

Cashiers can access:

- Products
- Categories
- Suppliers
- Customers
- Stock Management
- Sales and Invoices

Cashiers cannot access Reports or User Management.

## Technologies Used

- Python 3
- Tkinter
- MySQL
- mysql-connector-python
- bcrypt
- python-dotenv
- unittest
- Git
- GitHub

## Project Structure

```text
SmartStock/
├── app/
│   ├── config/
│   ├── models/
│   ├── repositories/
│   ├── services/
│   ├── utils/
│   ├── views/
│   └── main.py
├── database/
│   ├── schema.sql
│   ├── seed.sql
│   └── create_admin.py
├── tests/
├── .env
├── .gitignore
├── README.md
├── requirements.txt
└── run.py