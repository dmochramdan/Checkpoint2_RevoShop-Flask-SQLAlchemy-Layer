# RevoShop Database Design
## Current Development Phase

Checkpoint 3 — REST API Development and Quality Assurance

This checkpoint extends the existing RevoShop database and Flask-SQLAlchemy implementation into a complete REST API with input validation, error handling, automated testing, and load testing.

## Overview

RevoShop is a relational database project for an e-commerce platform built using PostgreSQL.

The project demonstrates database schema design, UUID-based identifiers, constraints, foreign keys, referential integrity, and relational queries.

## Technologies

- PostgreSQL
- pgAdmin 4
- SQL
- Git
- GitHub

## Database Tables

| Table | Description |
|---|---|
| users | Stores customer information |
| categories | Stores product categories |
| products | Stores product information |
| orders | Stores customer orders |
| order_items | Stores order line items |

## Database Relationships

- Users to Orders: One-to-Many
- Categories to Products: One-to-Many
- Orders to Order Items: One-to-Many
- Products to Order Items: One-to-Many
- Orders to Products: Many-to-Many

## Database Constraints

- UUID Primary Keys with automatic generation.
- Foreign Keys to maintain referential integrity.
- NOT NULL for mandatory fields.
- UNIQUE to prevent duplicate values.
- DEFAULT to assign initial values automatically.
- CHECK constraints to enforce business rules.

## Referential Actions

ON DELETE RESTRICT protects referenced users, categories, and products.

ON DELETE CASCADE removes related order items when an order is deleted.

## Project Structure

- schema.sql — Database structure and relationships.
- seed.sql — Sample data for all tables.
- queries.sql — SQL queries for filtering, sorting, joining, and aggregation.
- erd.png — Entity Relationship Diagram.
- .gitignore — Git configuration.

## Local Setup

1. Install PostgreSQL and pgAdmin 4.
2. Configure the PostgreSQL superuser password.
3. Connect to PostgreSQL using pgAdmin.
4. Create a new, empty database named revoshop_db.
5. Open Query Tool connected to revoshop_db.
6. Execute schema.sql.
7. Execute seed.sql.
8. Execute queries.sql.

Execute the schema and seed scripts once on a fresh database.

All primary keys are generated automatically using gen_random_uuid(). Foreign key values are retrieved using subqueries based on unique business identifiers.

## Entity Relationship Diagram

![RevoShop Database ERD](ERD-Diagram.png)

## Learning Objectives

- Relational database design.
- UUID based primary keys.
- Database constraints and foreign keys.
- One-to-Many and Many-to-Many relationships.
- Referential integrity.
- SQL queries and JOIN operations.
- Git version control.

## Project Status

Checkpoint 1 — RevoShop Database Design.