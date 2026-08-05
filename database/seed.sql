USE smartstock_db;

INSERT INTO categories (name, description)
VALUES
    ('Electronics', 'Electronic products and accessories'),
    ('Groceries', 'Daily-use grocery products'),
    ('Stationery', 'Office and school stationery');

INSERT INTO suppliers (
    name,
    contact_person,
    phone,
    email,
    address
)
VALUES (
    'Default Supplier',
    'Zain Ul Abideen',
    '+92 300 0000000',
    'supplier@smartstock.local',
    'Lahore, Pakistan'
);