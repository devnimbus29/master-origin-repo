from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("PalindromeCheck").getOrCreate()

number = input("Enter an integer: ").strip()

# Store the input as a string so Spark SQL can reverse and compare its digits.
spark.createDataFrame([(number,)], ["number"]).createOrReplaceTempView("input_number")

spark.sql("""
    SELECT number,
           CASE
               WHEN number = reverse(number) THEN 'Palindrome'
               ELSE 'Not a palindrome'
           END AS result
    FROM input_number
""").show(truncate=False)