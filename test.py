from pyspark.sql import SparkSession
from pyspark.sql import Row

def create_spark_session():
    spark = (
        SparkSession.builder
        .appName("MongoSparkConnectorDemo")
        # nạp thư viện connector
        .config("spark.jars.packages", "org.mongodb.spark:mongo-spark-connector_2.12:10.2.0")
        # URI đọc từ MongoDB
        .config("spark.mongodb.read.connection.uri", "mongodb://127.0.0.1:27017/mydb.mycollection")
        # URI ghi vào MongoDB
        .config("spark.mongodb.write.connection.uri", "mongodb://127.0.0.1:27017/mydb.mycollection")
        .getOrCreate()
    )
    return spark
