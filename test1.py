from pyspark.sql import SparkSession
from pyspark.sql import Row
import os

os.environ["PYSPARK_PYTHON"] = r"f:\python\code_connect_data\venv\Scripts\python.exe"
os.environ["PYSPARK_DRIVER_PYTHON"] = r"f:\python\code_connect_data\venv\Scripts\python.exe"

spark = SparkSession.builder.appName("Test").getOrCreate()

data = [Row(name="Alice", age=25), Row(name="Bob", age=30)]
df = spark.createDataFrame(data)
df.show()
