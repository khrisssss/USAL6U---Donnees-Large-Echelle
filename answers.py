from pymongo import MongoClient
from pprint import pprint
with MongoClient("mongodb://127.0.0.1:27017", serverSelectionTimeoutMS=5000) as client:
    #Q1. Display the list of databases accessible on the server.
    pprint(f"Question 1: {client.list_database_names()}")
    #Q2. Select the MoviesLens database created in section 4.
    pprint(f"Question 2: {client['MoviesLens'].list_collection_names()}")
    #Q3. Display the name of the currently selected database.
    pprint(f"Question 3: {client['MoviesLens'].name}")
    #Q4. Display the Python documentation for the find method (for example, use help on the method).
    #pprint(f"Question 4: {help(client['MoviesLens'].find)}")
    #Q5. Display one document from the movies collection.
    pprint(f"Question 5: {client['MoviesLens']['movies'].find_one()}")
    #Q6. Display one document from the users collection, limiting its movies array to itsfirst three elements in the result, without modifying the stored document.
  