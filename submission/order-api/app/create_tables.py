
# app/create_tables.py

import argparse

from sqlalchemy import text

from app.database import engine


# ---------------------------------------------------------
# PostgreSQL schema definitions
# ---------------------------------------------------------

TABLE_STATEMENTS = [
    """
    CREATE TABLE IF NOT EXISTS users (
        id              SERIAL PRIMARY KEY,
        email           TEXT NOT NULL UNIQUE,
        hashed_password TEXT NOT NULL,
        full_name       TEXT NOT NULL,
        role            TEXT NOT NULL DEFAULT 'member'
                        CHECK (role IN ('customer', 'member', 'admin')),
        created_at      TIMESTAMPTZ NOT NULL DEFAULT now()
    )
    """,

    """
    CREATE TABLE IF NOT EXISTS products (
        id          SERIAL PRIMARY KEY,
        name        TEXT NOT NULL,
        category    TEXT NOT NULL,
        description TEXT,
        price       NUMERIC(10, 2) NOT NULL CHECK (price >= 0),
        stock       INTEGER NOT NULL DEFAULT 0 CHECK (stock >= 0),
        created_at  TIMESTAMPTZ NOT NULL DEFAULT now()
    )
    """,

    """
    CREATE TABLE IF NOT EXISTS orders (
        id         SERIAL PRIMARY KEY,
        user_id    INTEGER NOT NULL
                   REFERENCES users(id) ON DELETE CASCADE,
        product_id INTEGER NOT NULL
                   REFERENCES products(id),
        quantity   INTEGER NOT NULL DEFAULT 1 CHECK (quantity > 0),
        status     TEXT NOT NULL DEFAULT 'pending'
                   CHECK (
                       status IN (
                           'pending',
                           'paid',
                           'shipped',
                           'delivered',
                           'cancelled'
                       )
                   ),
        created_at TIMESTAMPTZ NOT NULL DEFAULT now()
    )
    """,

    """
    CREATE TABLE IF NOT EXISTS documents (
        id          SERIAL PRIMARY KEY,
        content     TEXT        NOT NULL,
        source      TEXT,                  -- where the document came from
        embedding   vector(1536),          -- the reserved vector column
        created_at  TIMESTAMPTZ DEFAULT now()
    )
    """
]


# Additive changes for databases whose tables already exist. Safe to re-run.
ALTER_STATEMENTS = [
    "ALTER TABLE documents ADD COLUMN IF NOT EXISTS source TEXT",
]


INDEX_STATEMENTS = [
    "CREATE INDEX IF NOT EXISTS idx_orders_user_id ON orders(user_id)",
    "CREATE INDEX IF NOT EXISTS idx_orders_product_id ON orders(product_id)",
    "CREATE INDEX IF NOT EXISTS idx_orders_status ON orders(status)",
    "CREATE INDEX IF NOT EXISTS idx_orders_created_at ON orders(created_at)",
    "CREATE INDEX IF NOT EXISTS idx_products_category ON products(category)",
    "CREATE INDEX IF NOT EXISTS idx_documents_embedding_hnsw ON documents USING hnsw (embedding vector_cosine_ops)",
]


def create_tables(reset: bool = False):
    """
    Create the PostgreSQL extension, tables, and indexes.

    Args:
        reset:
            If True, drop existing tables before recreating them.
            WARNING: Existing table data will be deleted.
    """

    with engine.begin() as conn:

        # 1. Drop existing tables if reset is requested
        if reset:
            print("Dropping existing tables...")

            conn.execute(text("""
                DROP TABLE IF EXISTS
                    orders,
                    documents,
                    products,
                    users
                CASCADE
            """))

        # 2. Enable pgvector
        print("Enabling pgvector extension...")

        conn.execute(text("""
            CREATE EXTENSION IF NOT EXISTS vector
        """))

        # 3. Create tables
        for statement in TABLE_STATEMENTS:
            conn.execute(text(statement))

        print("Tables created successfully.")

        # 3b. Apply additive alterations to tables that already existed
        for statement in ALTER_STATEMENTS:
            conn.execute(text(statement))

        # 4. Create indexes
        for statement in INDEX_STATEMENTS:
            conn.execute(text(statement))

        print("Indexes created successfully.")

    print("Database schema initialization completed.")


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Create the Orders API database schema."
    )

    parser.add_argument(
        "--reset",
        action="store_true",
        help="Drop existing tables before recreating them."
    )

    args = parser.parse_args()

    if args.reset:
        print("WARNING: This will delete all existing table data.")

    create_tables(reset=args.reset)
