## Q1. Display the list of databases accessible on the server.

from pymongo import MongoClient
from pprint import pprint
with MongoClient("mongodb://127.0.0.1:27017",
                serverSelectionTimeoutMS=5000) as client:
    client.list_database_names()

    print(client.list_database_names())

result ['MoviesLens', 'admin', 'config', 'local']
******************************************************************************************************
## Q2. Select the MoviesLens database created in section 4.

from pymongo import MongoClient
from pprint import pprint
with MongoClient("mongodb://127.0.0.1:27017",
                serverSelectionTimeoutMS=5000) as client:
    db = client["MoviesLens"]
    pprint (db)

result Database(MongoClient(host=['127.0.0.1:27017'], document_class=dict, tz_aware=False, connect=True, serverselectiontimeoutms=5000), 'MoviesLens')

******************************************************************************************************
## Q3. Display the name of the currently selected database.







******************************************************************************************************
Q4. Display the Python documentation for the find method (for example, use help on
the method).