# app/seed_tables.py

import os
from dotenv import load_dotenv
import argparse
import json
import random

from datetime import datetime, timedelta, timezone
from decimal import Decimal

from sqlalchemy import text

from app.database import engine


# ---------------------------------------------------------
# Reproducible random generator
# ---------------------------------------------------------

rng = random.Random(0.42)


# ---------------------------------------------------------
# Seed configuration
# ---------------------------------------------------------

load_dotenv()

PASSWORD_HASH = os.getenv("PASSWORD_HASH")

if not PASSWORD_HASH:
    raise ValueError("PASSWORD_HASH is missing from .env")

FIRST_NAMES = [
    "Ada", "Grace", "Linus", "Alan",
    "Edsger", "Donald", "Barbara", "Margaret",
    "Ken", "Dennis", "Guido", "James",
    "Bjarne", "John", "Tim", "Brian"
]

LAST_NAMES = [
    "Lovelace", "Hopper", "Torvalds", "Turing",
    "Dijkstra", "Knuth", "Liskov", "Hamilton",
    "Thompson", "Ritchie", "Rossum", "Gosling",
    "Stroustrup", "McCarthy", "Berners-Lee", "Kernighan"
]

PRODUCT_PREFIXES = [
    "Aero", "Nova", "Pulse", "Vertex",
    "Lumen", "Atlas", "Orbit", "Quartz"
]

PRODUCT_TYPES = [
    "Keyboard", "Monitor", "Mouse", "Webcam",
    "Headset", "Desk Lamp", "Laptop Stand",
    "Office Chair", "Notebook", "Backpack",
    "Water Bottle", "Desk Mat"
]

CATEGORIES = [
    "Electronics", "Accessories", "Furniture",
    "Office", "Lifestyle"
]

ORDER_STATUSES = [
    "pending",
    "paid", "paid",
    "shipped", "shipped",
    "delivered", "delivered", "delivered", "delivered",
    "cancelled"
]


# ---------------------------------------------------------
# Document seed data
# ---------------------------------------------------------

DOCUMENTS = [
    (
        "Shipping policy",
        "We ship all in-stock orders within 2 business days. "
        "Standard delivery takes 3-5 business days; express "
        "delivery arrives the next business day. You receive "
        "a tracking link by email as soon as your order ships.",
        "help-center",
        {"topic": "shipping"}
    ),
    (
        "International shipping",
        "We currently ship to most countries in Europe and North "
        "America. International orders may take 7-14 business "
        "days and can be subject to customs duties, which are "
        "the responsibility of the recipient.",
        "help-center",
        {"topic": "shipping"}
    ),
    (
        "Return policy",
        "Unused items in their original packaging can be returned "
        "within 30 days of delivery for a full refund. Start a "
        "return from your account's Orders page; we email a "
        "prepaid shipping label once the request is approved.",
        "help-center",
        {"topic": "returns"}
    ),
    (
        "Refund timing",
        "Refunds are issued to your original payment method within "
        "5-7 business days after we receive and inspect the "
        "returned item. You will get an email confirmation when "
        "the refund is processed.",
        "help-center",
        {"topic": "returns"}
    ),
    (
        "Exchanges",
        "We do not offer direct exchanges. To swap an item for "
        "a different size or model, return the original for a "
        "refund and place a new order. This keeps the process "
        "fast and transparent.",
        "help-center",
        {"topic": "returns"}
    ),
    (
        "Warranty coverage",
        "Electronics come with a 1-year limited warranty covering "
        "manufacturing defects. The warranty does not cover "
        "accidental damage, water damage, or normal wear. Keep "
        "your order confirmation as proof of purchase.",
        "help-center",
        {"topic": "warranty"}
    ),
    (
        "Damaged on arrival",
        "If your item arrives damaged, contact support within "
        "48 hours with photos of the product and packaging. "
        "We will send a replacement at no cost or issue a full "
        "refund, whichever you prefer.",
        "help-center",
        {"topic": "warranty"}
    ),
    (
        "Accepted payment methods",
        "We accept Visa, Mastercard, American Express, and PayPal. "
        "Payment is captured when your order ships, not when it "
        "is placed. We never store full card numbers on our servers.",
        "help-center",
        {"topic": "payments"}
    ),
    (
        "Payment declined",
        "A declined payment is usually caused by an incorrect "
        "billing address, insufficient funds, or a bank security "
        "hold. Double-check your details and try again, or "
        "contact your bank if the problem persists.",
        "help-center",
        {"topic": "payments"}
    ),
    (
        "Creating an account",
        "Click Sign Up, enter your email and a strong password, "
        "and verify your email address through the link we send. "
        "An account lets you track orders, save addresses, "
        "and start returns.",
        "help-center",
        {"topic": "account"}
    ),
    (
        "Resetting your password",
        "On the login page, choose Forgot Password and enter "
        "your email. We send a secure reset link valid for "
        "one hour. For your safety, password reset links "
        "can only be used once.",
        "help-center",
        {"topic": "account"}
    ),
    (
        "Updating your address",
        "Open Account > Addresses to add or edit shipping "
        "addresses. Changing an address does not affect orders "
        "that have already shipped. The default address is "
        "used to pre-fill checkout.",
        "help-center",
        {"topic": "account"}
    ),
    (
        "Order status meanings",
        "Pending means we have received your order but not yet "
        "charged it. Paid means payment succeeded. Shipped "
        "means it is on the way. Delivered means it arrived. "
        "Cancelled means the order was voided and not charged.",
        "help-center",
        {"topic": "orders"}
    ),
    (
        "Cancelling an order",
        "You can cancel an order for free while it is still "
        "Pending or Paid. Once an order is Shipped it can no "
        "longer be cancelled, but you may return it after "
        "delivery under our return policy.",
        "help-center",
        {"topic": "orders"}
    ),
    (
        "Tracking your order",
        "Open the order from your Orders page to see its current "
        "status and tracking link. Tracking information can "
        "take up to 24 hours to appear after an order is "
        "marked Shipped.",
        "help-center",
        {"topic": "orders"}
    ),
    (
        "Out-of-stock items",
        "When an item shows zero stock you can join its waitlist "
        "to be emailed when it returns. Popular electronics "
        "are usually restocked within two weeks.",
        "help-center",
        {"topic": "catalog"}
    ),
    (
        "Keyboard care guide",
        "Keep your keyboard clean by unplugging it and using "
        "compressed air between the keys. Avoid eating over "
        "the keyboard. Most keycaps can be gently removed "
        "and washed with mild soap and dried fully before refitting.",
        "product-guide",
        {"category": "Electronics"}
    ),
    (
        "Monitor setup tips",
        "Position your monitor an arm's length away with the "
        "top of the screen at eye level to reduce neck strain. "
        "Lower the brightness to match your room and enable "
        "night mode in the evening for comfort.",
        "product-guide",
        {"category": "Electronics"}
    ),
    (
        "Webcam privacy",
        "Our webcams include a physical privacy shutter. Slide "
        "it closed when the camera is not in use. The indicator "
        "light is hard-wired to the sensor, so it always shows "
        "when the camera is active.",
        "product-guide",
        {"category": "Electronics"}
    ),
    (
        "Office chair assembly",
        "Attach the wheels to the base first, then the gas "
        "cylinder, then the seat and backrest. Hand-tighten "
        "all bolts before fully torquing them. Assembly takes "
        "about 15 minutes with the included tool.",
        "product-guide",
        {"category": "Furniture"}
    ),
    (
        "Desk lamp brightness",
        "The desk lamp has three brightness levels and two "
        "colour temperatures. Tap the touch panel to cycle "
        "brightness; hold it to switch between warm and cool "
        "light. It remembers your last setting.",
        "product-guide",
        {"category": "Office"}
    ),
    (
        "Backpack water resistance",
        "The backpack fabric is water-resistant, not waterproof. "
        "It handles light rain, but in heavy downpours use "
        "the included rain cover. Do not machine wash; "
        "spot-clean with a damp cloth instead.",
        "product-guide",
        {"category": "Lifestyle"}
    ),
    (
        "Water bottle cleaning",
        "Hand-wash the bottle daily with warm soapy water and "
        "let it air-dry upside down. The lid is dishwasher-safe "
        "on the top rack. Do not put boiling liquids in an "
        "insulated bottle.",
        "product-guide",
        {"category": "Lifestyle"}
    ),
    (
        "Bulk and business orders",
        "For orders over 25 units, contact our business team "
        "for volume pricing and consolidated invoicing. "
        "Business accounts can also request net-30 payment "
        "terms after a credit check.",
        "help-center",
        {"topic": "business"}
    ),
    (
        "Gift options",
        "At checkout you can mark an order as a gift to hide "
        "prices on the packing slip and add a short message. "
        "Gift receipts let the recipient return items without "
        "seeing the original price.",
        "help-center",
        {"topic": "orders"}
    ),
    (
        "Loyalty points",
        "You earn one point per dollar spent on delivered orders. "
        "Every 100 points is worth a five-dollar discount at "
        "checkout. Points expire 12 months after they are earned.",
        "help-center",
        {"topic": "account"}
    ),
    (
        "Privacy of your data",
        "We store only the data needed to fulfil your orders "
        "and never sell it. You can request a copy or deletion "
        "of your personal data at any time from Account > Privacy.",
        "help-center",
        {"topic": "privacy"}
    ),
    (
        "Contacting support",
        "Reach support by email at help@example.com or via "
        "live chat from 9am to 6pm on weekdays. Most email "
        "enquiries are answered within one business day.",
        "help-center",
        {"topic": "support"}
    ),
    (
        "Price matching",
        "If you find the same item cheaper at a major retailer "
        "within 14 days of purchase, contact support with a "
        "link and we will refund the difference, subject to "
        "verification.",
        "help-center",
        {"topic": "payments"}
    ),
    (
        "Sustainability",
        "We use recyclable packaging and consolidate shipments "
        "to cut emissions. Electronics can be returned at end "
        "of life through our free recycling program; request "
        "a label from support.",
        "help-center",
        {"topic": "sustainability"}
    )
]


# ---------------------------------------------------------
# Generate seed records
# ---------------------------------------------------------

def generate_users(now):
    users = []

    for i in range(1, 1001):
        full_name = (
            f"{rng.choice(FIRST_NAMES)} "
            f"{rng.choice(LAST_NAMES)}"
        )

        role = "admin" if rng.random() < 0.03 else "member"

        users.append({
            "email": f"user{i}@example.com",
            "hashed_password": PASSWORD_HASH,
            "full_name": full_name,
            "role": role,
            "created_at": now - timedelta(
                days=rng.random() * 730
            )
        })

    return users


def generate_products(now):
    products = []

    for i in range(1, 201):
        name = (
            f"{rng.choice(PRODUCT_PREFIXES)} "
            f"{rng.choice(PRODUCT_TYPES)} {i}"
        )

        price = Decimal(
            str(rng.random() * 480 + 5)
        ).quantize(Decimal("0.01"))

        products.append({
            "name": name,
            "category": rng.choice(CATEGORIES),
            "description": "Sample product used for course exercises.",
            "price": price,
            "stock": int(rng.random() * 500),
            "created_at": now - timedelta(
                days=rng.random() * 365
            )
        })

    return products


def generate_orders(now):
    orders = []

    for _ in range(30000):
        orders.append({
            "user_id": rng.randint(1, 1000),
            "product_id": rng.randint(1, 200),
            "quantity": rng.randint(1, 5),
            "status": rng.choice(ORDER_STATUSES),
            "created_at": now - timedelta(
                days=rng.random() * 365
            )
        })

    return orders


def generate_documents():
    documents = []

    for title, content, source, metadata in DOCUMENTS:
        documents.append({
            "title": title,
            "content": content,
            "source": source,
            "metadata": json.dumps(metadata)
        })

    return documents


# ---------------------------------------------------------
# Insert records
# ---------------------------------------------------------

def execute_batch(conn, statement, records, batch_size=1000):
    for start in range(0, len(records), batch_size):
        batch = records[start:start + batch_size]
        conn.execute(statement, batch)


def seed_tables():
    now = datetime.now(timezone.utc)

    print("Generating seed data...")

    users = generate_users(now)
    products = generate_products(now)
    orders = generate_orders(now)
    documents = generate_documents()

    print(f"Users: {len(users):,}")
    print(f"Products: {len(products):,}")
    print(f"Orders: {len(orders):,}")
    print(f"Documents: {len(documents):,}")

    # SQLAlchemy statements
    user_stmt = text("""
        INSERT INTO users (
            email,
            hashed_password,
            full_name,
            role,
            created_at
        )
        VALUES (
            :email,
            :hashed_password,
            :full_name,
            :role,
            :created_at
        )
    """)

    product_stmt = text("""
        INSERT INTO products (
            name,
            category,
            description,
            price,
            stock,
            created_at
        )
        VALUES (
            :name,
            :category,
            :description,
            :price,
            :stock,
            :created_at
        )
    """)

    order_stmt = text("""
        INSERT INTO orders (
            user_id,
            product_id,
            quantity,
            status,
            created_at
        )
        VALUES (
            :user_id,
            :product_id,
            :quantity,
            :status,
            :created_at
        )
    """)

    document_stmt = text("""
        INSERT INTO documents (
            title,
            content,
            source,
            metadata
        )
        VALUES (
            :title,
            :content,
            :source,
            CAST(:metadata AS JSONB)
        )
    """)

    # All operations are inside one transaction.
    # If an insertion fails, the TRUNCATE is rolled back too.
    with engine.begin() as conn:

        print("Clearing existing records...")

        conn.execute(text("""
            TRUNCATE TABLE
                orders,
                documents,
                products,
                users
            RESTART IDENTITY CASCADE
        """))

        print("Inserting users...")
        execute_batch(conn, user_stmt, users)

        print("Inserting products...")
        execute_batch(conn, product_stmt, products)

        print("Inserting orders...")
        execute_batch(conn, order_stmt, orders)

        print("Inserting documents...")
        execute_batch(conn, document_stmt, documents)

    print("Database seeding completed successfully!")


# ---------------------------------------------------------
# Main
# ---------------------------------------------------------

if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Seed the Orders API database."
    )

    parser.add_argument(
        "--reset",
        action="store_true",
        help="Confirm that existing records should be deleted before seeding."
    )

    args = parser.parse_args()

    if not args.reset:
        parser.error(
            "This script deletes existing records before seeding. "
            "Run again with --reset to confirm."
        )

    seed_tables()
