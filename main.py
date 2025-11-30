import argparse, logging
import pandas as pd
from pyflow.utils import load_config
from pyflow.extractors import CSVExtractor, JSONExtractor
from pyflow.transformers import transform_records, to_dataframe, flatten_covid_json
from pyflow.loaders import MySQLLoader
from pyflow.exceptions import PyFlowError

logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')
logger = logging.getLogger('pyflow')


def run_pipeline(config_path: str):
    cfg = load_config(config_path)
    files = cfg.get('files', [])
    db = cfg.get('database', {'host': 'localhost', 'user': 'root', 'password': 'Yashi@1412', 'database': 'pyflow_demo', 'port': 3306})

    loader = MySQLLoader(db)  # ✅ Use MySQLLoader

    for f in files:
        path = f.get('path')
        ftype = f.get('type', 'csv').lower()
        table_name = f.get('table', 'pyflow_data')

        logger.info('Processing file: %s (%s)', path, ftype)

        # ---------------- CSV ----------------
        if ftype == 'csv':
            # Use pandas chunking if file is big
            chunksize = cfg.get('chunk_size', 100000)
            for chunk in pd.read_csv(path, chunksize=chunksize):
                transformed = transform_records(chunk.to_dict(orient='records'))
                loader.load(transformed, table_name=table_name)

        # ---------------- JSON ----------------
        elif ftype == 'json':
            ext = JSONExtractor(path)
            records_gen = ext.extract()              # generator
            records_list = list(records_gen)         # convert to list

            # If nested dict (like COVID), flatten it
            if len(records_list) == 1 and isinstance(records_list[0], dict):
                nested_dict = records_list[0]
                flat_records = flatten_covid_json(nested_dict)
            else:
                flat_records = records_list

            # Transform & clean
            transformed = transform_records(flat_records)
            loader.load(transformed, table_name=table_name)

        else:
            logger.error('Unsupported file type: %s', ftype)
            continue

        logger.info('Finished processing %s', path)

    logger.info('ETL pipeline finished successfully!')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--config', required=True, help='Path to config.yaml or config.json')
    args = parser.parse_args()
    try:
        run_pipeline(args.config)
    except PyFlowError as e:
        logger.exception('Pipeline failed: %s', e)
