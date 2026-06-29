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

from pyspark.sql.functions import sum as _sum

df_silver = spark.read.table("Sales_Silver")
display(df_silver)





# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_gold_region = df_silver.groupBy("region") \
    .agg(_sum("amount").alias("total_sales"))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(df_gold_region)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_gold_segment = df_silver.groupBy("segment") \
    .agg(_sum("amount").alias("total_sales"))

display(df_gold_segment)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_gold_region.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable("Sales_Gold_Region")

df_gold_segment.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable("Sales_Gold_Segment")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
