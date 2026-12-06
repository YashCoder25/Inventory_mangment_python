# Inventory Management System

A console-based inventory management application written in Python. The application uses `db.json` as its local database and supports PIN-protected access, product management, product search, and inventory updates.

## Features

- PIN-based application access
- Add new products with automatically generated product IDs
- View all products in a formatted table
- Search products by product ID or product name
- Update a product's name, category, purchase price, selling price, or quantity
- Store all product data in `db.json`
- Reject negative prices and quantities

Menu options 5 through 9 are currently placeholders:

- Delete Product
- Stock In
- Stock Out
- Low Stock Report
- Inventory Value

The program processes one menu selection per run.

## Requirements

- Python 3
- No third-party packages

## Database

The application reads and updates `db.json` in the project directory. The JSON file contains an application PIN and a list of products:

```json
{
  "PIN": "1234",
  "products": [
    {
      "product_id": "P001",
      "name": "Wireless Keyboard",
      "category": "Electronics",
      "purchase_price": 500.0,
      "selling_price": 750.0,
      "quantity": 25
    }
  ]
}
```

Product fields:

| Field | Description |
| --- | --- |
| `product_id` | Unique product identifier, such as `P001` |
| `name` | Product name |
| `category` | Product category |
| `purchase_price` | Cost price in rupees |
| `selling_price` | Sale price in rupees |
| `quantity` | Number of units currently in stock |

The default PIN is `1234`. Keep it private and change it in `db.json` if needed. The application exits if `db.json` is missing or invalid.

## Running the Application

From the project directory, run:

```bash
python main.py
```

Enter the application PIN when prompted. The default PIN is:

```text
1234
```

After access is granted, choose an option from the menu.

## Menu Options

| Option | Action | Status |
| --- | --- | --- |
| 1 | Add Product | Available |
| 2 | View Products | Available |
| 3 | Search Product | Available |
| 4 | Update Product | Available |
| 5 | Delete Product | Coming soon |
| 6 | Stock In | Coming soon |
| 7 | Stock Out | Coming soon |
| 8 | Low Stock Report | Coming soon |
| 9 | Inventory Value | Coming soon |
| 10 | Exit | Available |

## Example Data

The included `db.json` starts with 15 products across several categories, including:

- Electronics
- Storage
- Accessories
- Audio
