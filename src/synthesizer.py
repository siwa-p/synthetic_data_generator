from sdv.multi_table import HMASynthesizer
from utilities.logging import get_logger
logger = get_logger()

def get_synthesizer(data, metadata):
    synthesizer = HMASynthesizer(metadata)
    logger.info("Initializing HMASynthesizer with metadata.")

    # Set table parameters for bills to enforce min/max values on amounts
    synthesizer.set_table_parameters(
        table_name='bills',
        table_parameters={
            'enforce_min_max_values': True,
            'default_distribution': 'truncnorm'
        }
    )
    logger.info("Set table parameters for bills table to enforce min/max values.")

    # Set table parameters for transactions to enforce realistic amounts
    synthesizer.set_table_parameters(
        table_name='transactions',
        table_parameters={
            'enforce_min_max_values': True,
            'default_distribution': 'truncnorm'
        }
    )
    logger.info("Set table parameters for transactions table to enforce min/max values.")

    synthesizer.fit(data)
    logger.info("HMASynthesizer fitted to the data.")
    return synthesizer