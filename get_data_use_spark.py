from pyspark.sql import SparkSession
from config import MYSQL_CONFIG, MONGODB_CONFIG
from pymongo import MongoClient

def create_session_spark() -> SparkSession:
    return (
        SparkSession.builder
        .appName("test")
        .config("spark.jars", "jar/mysql-connector-j-9.4.0.jar")
        .getOrCreate()
    )

def read_file(file_name):
    with open(file_name, 'r') as f:
        query = f.read()
    
    return query

def get_total_amount_df(spark):
    query = read_file('sql/query.sql')
    # print(query)
    df = spark.read \
        .format("jdbc") \
        .option("url", MYSQL_CONFIG["url"]) \
        .option("driver", MYSQL_CONFIG["driver"]) \
        .option("dbtable", query) \
        .option("user", MYSQL_CONFIG["user"]) \
        .option("password", MYSQL_CONFIG["password"]) \
        .load()

    return df

def main():
    spark = create_session_spark()
    df = get_total_amount_df(spark)
    df = df.withColumn("total_amount", df["total_amount"].cast("double"))
    # df.show()
    data = [row.asDict() for row in df.collect()]
    client = MongoClient(MONGODB_CONFIG["mongodb_uri"])
    db = client[MONGODB_CONFIG["database"]]
    collection = db[MONGODB_CONFIG["collection"]]
    collection.insert_many(data)
    spark.stop()


if __name__ == '__main__':
    main()