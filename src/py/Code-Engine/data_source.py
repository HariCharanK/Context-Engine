from dotenv import load_dotenv
import logging
import os
import random
import subprocess
import time

from git import Repo
from pymilvus import MilvusClient
from pymilvus import DataType

log = logging.getLogger()

repo_root = subprocess.check_output(['git', 'rev-parse', '--show-toplevel'], text=True).strip()
load_dotenv(os.path.join(repo_root, '.env'))

milvus_uri = os.environ.get('MILVUS_URI')
token = os.environ.get('ZILLIZ_API_KEY')

milvus_client = MilvusClient(uri=milvus_uri, token=token)
log.info(f"Connected to DB: {milvus_uri} successfully")