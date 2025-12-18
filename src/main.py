from utilities.logging import get_logger
from utilities.metadata import get_data, get_metadata
from synthesizer import get_synthesizer
from utilities.load_db import load_data_to_db
import pandas as pd
import os
logger = get_logger()
synthetic_data_folder = 'data/synthetic_data'

# claude suggested fix for categorical columns
def fix_synthetic_data(synthetic_data, original_data):
    """Fix synthetic data to match original patterns"""
    category_type_map = dict(zip(
        original_data['categories']['name'],
        original_data['categories']['type']
    ))

    bill_amount_map = dict(zip(
        original_data['bills']['title'],
        original_data['bills']['amount']
    ))
    if 'categories' in synthetic_data:
        synthetic_data['categories']['type'] = synthetic_data['categories']['name'].map(
            lambda name: category_type_map.get(name, 'expense')
        )
        logger.info("Fixed category types to match original data patterns.")

    # Fix bills: ensure correct amount for each bill title
    if 'bills' in synthetic_data:
        synthetic_data['bills']['amount'] = synthetic_data['bills']['title'].map(
            lambda title: bill_amount_map.get(title, synthetic_data['bills']['amount'])
        )
        logger.info("Fixed bill amounts to match original data patterns.")
    return synthetic_data


def main():
    data = get_data()
    metadata = get_metadata()
    synthesizer = get_synthesizer(data, metadata)
    logger.info("Synthesizer created successfully.")
    synthetic_data = synthesizer.sample(scale=5)
    logger.info("Synthetic data generated using HMASynthesizer.")
    # Fix synthetic data to match original patterns
    synthetic_data = fix_synthetic_data(synthetic_data, data)
    logger.info("Applied post-processing fixes to synthetic data.")
    load_data_to_db(synthetic_data)
    logger.info("Synthetic data loaded into the database.")
if __name__ == "__main__":
    main()