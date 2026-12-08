BLOG API
========

A simple REST API for blog posts, built with Flask and MongoDB.


REQUIRED CONFIGURATION
----------------------

1. Python 3.12 or newer
   Download: https://www.python.org/downloads/

2. Flask and PyMongo
   Install with:
       pip install flask pymongo

3. MongoDB Community Server
   Download: https://www.mongodb.com/try/download/community
   (On Windows, install it as a service so it starts automatically.)

   Connection link:
   Use the connection link your MongoDB gives you. You can see it in
   MongoDB Compass when you connect. A default local install uses:
       mongodb://localhost:27017
   If yours is different, put it in app.py on this line:
       client = MongoClient("your-connection-link")

4. Database
   Database name:    Blog
   Collection name:  Post
   You don't need to create these. MongoDB creates them when the first post is saved.


HOW TO RUN
----------

1. Check that MongoDB is running
   - Press the Windows key, type "Services" and open it.
   - Find "MongoDB Server (MongoDB)" in the list. Its status should say "Running".
   - If it doesn't, right-click it and choose "Start".

2. Open a terminal in the project folder
   - In VS Code: File > Open Folder, choose the project folder,
     then Terminal > New Terminal.
   - Or open PowerShell and go to the folder, for example:
       cd C:\Users\<your-name>\Downloads\blog-api

3. Start the API
   - In the terminal, run:
       python app.py
   - When it works, you will see a line like:
       Running on http://127.0.0.1:5000
   - Keep this terminal open. Closing it stops the API.

4. Send requests with Postman
   - Open Postman and click New > HTTP Request.
   - Set the method and URL for what you want to do (in the links below, 1 is the
     post's ID: change it to the post you want).
   - Click Send. The result and status code appear at the bottom.

   Create a post
     Method: POST
     URL:    http://127.0.0.1:5000/upload
     Data:   Body > raw > JSON, with title, content, category and tags:
             {
               "title": "My First Blog Post",
               "content": "This is my first post.",
               "category": "Technology",
               "tags": ["Tech", "Programming"]
             }

   View all posts
     Method: GET
     URL:    http://127.0.0.1:5000/posts
     Data:   none

   View one post
     Method: GET
     URL:    http://127.0.0.1:5000/posts/1
     Data:   none

   Update a post
     Method: POST
     URL:    http://127.0.0.1:5000/posts/update/1
     Data:   Body > raw > JSON, with all four fields and their new
             values (same format as Create a post)

   Delete a post
     Method: POST
     URL:    http://127.0.0.1:5000/posts/delete/1
     Data:   none

5. Stop the API
   - Click in the terminal and press Ctrl + C.

ENDPOINTS
---------

Create a post      POST  http://127.0.0.1:5000/upload
View all posts     GET   http://127.0.0.1:5000/posts
View one post      GET   http://127.0.0.1:5000/posts/1
Update a post      POST  http://127.0.0.1:5000/posts/update/1
Delete a post      POST  http://127.0.0.1:5000/posts/delete/1

(1 is the post's ID: change it to the post you want.)
