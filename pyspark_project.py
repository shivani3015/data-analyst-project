from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("EmployeeData").getOrCreate()

data = [
(1,"Shivani",50000),
(2,"Aman",45000),
(3,"Riya",60000)
]

df = spark.createDataFrame(data,["ID","Name","Salary"])

df.show()

# Filter Salary > 50000
df.filter(df.Salary > 50000).show()
