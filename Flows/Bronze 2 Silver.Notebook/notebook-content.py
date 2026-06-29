# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "1b9f50b2-ae08-4573-8ec6-4a4c7309b441",
# META       "default_lakehouse_name": "SalesLakehouse_DEV",
# META       "default_lakehouse_workspace_id": "0f7d19c4-9aa1-44d9-a842-28b836d584d8",
# META       "known_lakehouses": [
# META         {
# META           "id": "1b9f50b2-ae08-4573-8ec6-4a4c7309b441"
# META         }
# META       ]
# META     }
# META   }
# META }

# CELL ********************

df_sales_bronze = spark.read.csv("Files/bronze/sales", header=True, inferSchema=True)
df_customers_bronze = spark.read.csv("Files/bronze/customers", header=True, inferSchema=True)

display(df_sales_bronze)
display(df_customers_bronze)


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_sales_silver = df_sales_bronze.dropDuplicates()
df_customers_silver = df_customers_bronze.dropDuplicates()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_silver_joined = df_sales_silver.join(df_customers_silver, on="customer_id", how="left")
display(df_silver_joined)


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_silver_joined.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable("Sales_Silver")


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(df_silver_joined)
display(df_silver_joined)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
