from neo4j import GraphDatabase

URI = "neo4j+s://60a3c555.databases.neo4j.io"
USERNAME = "neo4j"
PASSWORD = "f0ZGkLs094l4_RwCSf4odMlU7FUDkIe6OQqkFyO-8OA"

driver = GraphDatabase.driver(URI, auth=(USERNAME, PASSWORD))

try:
    driver.verify_connectivity()
    print("Successfully connected to Neo4j AuraDB!")

except Exception as e:
    print("Connection failed:", e)

finally:
    driver.close()