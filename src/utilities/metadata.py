from sdv.io.local import CSVHandler
from sdv.metadata import Metadata
from utilities.logging import get_logger
logger = get_logger()
folder_name = 'data/seed_data'
file_names = ['bills.csv', 'categories.csv', 'goals.csv', 'transactions.csv', 'users.csv', 'goal_transactions.csv']


def get_data():
    connector = CSVHandler()
    data = connector.read(
        folder_name=folder_name,
        file_names=file_names,
        read_csv_parameters={
            'parse_dates': False,
            'encoding':'latin-1'
        }
    )
    logger.info("CSV files read successfully for metadata generation.")
    return data

def get_metadata():
    data = get_data()
    metadata = Metadata.detect_from_dataframes(data)
    logger.info("Metadata detected from dataframes.")
    add_relationships(metadata)
    logger.info("Relationships added to metadata.")
    return metadata
    
def add_relationships(metadata):
    metadata.add_relationship(
        parent_table_name='users',
        child_table_name='categories',
        parent_primary_key='id',
        child_foreign_key='user_id'
    )
    metadata.add_relationship(
        parent_table_name='users',
        child_table_name='bills',
        parent_primary_key='id',
        child_foreign_key='user_id'
    )
    metadata.add_relationship(
        parent_table_name='users',
        child_table_name='goals',
        parent_primary_key='id',
        child_foreign_key='user_id'
    )
    metadata.add_relationship(
        parent_table_name='users',
        child_table_name='transactions',
        parent_primary_key='id',
        child_foreign_key='user_id'
    )
    metadata.add_relationship(
        parent_table_name='categories',
        child_table_name='transactions',
        parent_primary_key='id',
        child_foreign_key='category_id'
    )

    metadata.add_relationship(
        parent_table_name='bills',
        child_table_name='transactions',
        parent_primary_key='id',
        child_foreign_key='bill_id'
    )

    metadata.add_relationship(
        parent_table_name='goals',
        child_table_name='goal_transactions',
        parent_primary_key='id',
        child_foreign_key='goal_id'
    )
    metadata.add_relationship(
        parent_table_name='transactions',
        child_table_name='goal_transactions',
        parent_primary_key='id',
        child_foreign_key='transaction_id'
    )
    return metadata
