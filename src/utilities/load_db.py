from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
import pandas as pd
from dotenv import load_dotenv
import os
from utilities.logging import get_logger

logger = get_logger()

load_dotenv(override=True)
POSTGRES_URL = os.getenv('POSTGRES_URL')
engine = create_engine(POSTGRES_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def load_data_to_db(synthetic_data: dict):
    session = SessionLocal()
    load_users(synthetic_data['users'], session)
    load_categories(synthetic_data['categories'], session)
    load_bills(synthetic_data['bills'], session)
    load_transactions(synthetic_data['transactions'], session)
    load_goals(synthetic_data['goals'],session)
    load_goal_transactions(synthetic_data['goal_transactions'],session)
    

def load_users(users: pd.DataFrame, session):
    try:
        for _, row in users.iterrows():
            session.execute(
                text("""
                INSERT INTO users (id, name, email, password_hash, balance)
                VALUES (:id, :name, :email, :password_hash, :balance)
                """),
                {
                    'id': int(row['id']),
                    'name': row['name'],
                    'email': row['email'],
                    'password_hash': row['password_hash'],
                    'balance': float(row['balance'])
                }
            )
        session.commit()
        logger.info(f"✓ Loaded {len(users)} users")
    except Exception as e:
        session.rollback()
        logger.error(f"✗ Error loading users: {e}")
        raise
    finally:
        session.close()

def load_categories(categories: pd.DataFrame, session):
    try:
        for _, row in categories.iterrows():
            user_id = None if pd.isna(row['user_id']) else int(row['user_id'])
            session.execute(
                text("""
                INSERT INTO categories (id, name, type, user_id)
                VALUES (:id, :name, :type, :user_id)
                """),
                {
                    'id': int(row['id']),
                    'name': row['name'],
                    'type': row['type'],
                    'user_id': user_id
                }
            )
        session.commit()
        logger.info(f"✓ Loaded {len(categories)} categories")
    except Exception as e:
        session.rollback()
        logger.error(f"✗ Error loading categories: {e}")
        raise
    finally:
        session.close()

def load_bills(bills: pd.DataFrame, session):
    try:
        for _, row in bills.iterrows():
            last_paid = None if pd.isna(row['last_paid_date']) else row['last_paid_date']
            session.execute(
                text("""
                INSERT INTO bills (id, user_id, title, amount, due_date, recurrence, last_paid_date)
                VALUES (:id, :user_id, :title, :amount, :due_date, :recurrence, :last_paid_date)
                """),
                {
                    'id': int(row['id']),
                    'user_id': int(row['user_id']),
                    'title': row['title'],
                    'amount': float(row['amount']),
                    'due_date': row['due_date'],
                    'recurrence': row['recurrence'],
                    'last_paid_date': last_paid
                }
            )
        session.commit()
        logger.info(f"✓ Loaded {len(bills)} bills")
    except Exception as e:
        session.rollback()
        logger.error(f"✗ Error loading bills: {e}")
        raise
    finally:
        session.close()

def load_transactions(transactions: pd.DataFrame, session):
    try:
        for _, row in transactions.iterrows():
            bill_id = None if pd.isna(row['bill_id']) else int(row['bill_id'])

            # Determine transaction type based on amount
            transaction_type = 'expense' if float(row['amount']) < 0 else 'income'

            session.execute(
                text("""
                INSERT INTO transactions
                (id, user_id, category_id, amount, description, transaction_date, bill_id, transaction_type, account_name)
                VALUES (:id, :user_id, :category_id, :amount, :description, :transaction_date, :bill_id, :transaction_type, :account_name)
                """),
                {
                    'id': int(row['id']),
                    'user_id': int(row['user_id']),
                    'category_id': int(row['category_id']),
                    'amount': float(row['amount']),
                    'description': row['description'],
                    'transaction_date': row['transaction_date'],
                    'bill_id': bill_id,
                    'transaction_type': transaction_type,
                    'account_name': None
                }
            )
        session.commit()
        logger.info(f"✓ Loaded {len(transactions)} transactions")
    except Exception as e:
        session.rollback()
        logger.error(f"✗ Error loading transactions: {e}")
        raise
    finally:
        session.close()

def load_goals(goals: pd.DataFrame, session):
    try:
        for _, row in goals.iterrows():
            deadline = None if pd.isna(row['deadline']) else row['deadline']
            session.execute(
                text("""
                INSERT INTO goals (id, user_id, name, target_amount, deadline, status)
                VALUES (:id, :user_id, :name, :target_amount, :deadline, :status)
                """),
                {
                    'id': int(row['id']),
                    'user_id': int(row['user_id']),
                    'name': row['name'],
                    'target_amount': float(row['target_amount']),
                    'deadline': deadline,
                    'status': row['status']
                }
            )
        session.commit()
        logger.info(f"✓ Loaded {len(goals)} goals")
    except Exception as e:
        session.rollback()
        logger.error(f"✗ Error loading goals: {e}")
        raise
    finally:
        session.close()

def load_goal_transactions(goal_transactions: pd.DataFrame, session):
    try:
        for _, row in goal_transactions.iterrows():
            session.execute(
                text("""
                INSERT INTO goal_transactions (id, goal_id, transaction_id)
                VALUES (:id, :goal_id, :transaction_id)
                """),
                {
                    'id': int(row['id']),
                    'goal_id': int(row['goal_id']),
                    'transaction_id': int(row['transaction_id'])
                }
            )
        session.commit()
        logger.info(f"✓ Loaded {len(goal_transactions)} goal_transactions")
    except Exception as e:
        session.rollback()
        logger.error(f"✗ Error loading goal_transactions: {e}")
        raise
    finally:
        session.close()