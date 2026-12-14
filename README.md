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

4. Start the API
   Open a terminal in the folder with app.py and run:
       python app.py
   Leave it running while you use Postman.

5. Send requests with Postman
   - Open Postman and click New > HTTP Request.
   - Set the method and URL for what you want to do.
   - Click Send. The result and status code appear at the bottom.

   In the URLs below, replace \<id\> with the ID of the post, for example 1.

   ---

   - Create a post

     Method: POST

     URL: http://127.0.0.1:5000/upload

     Data: Body > raw > JSON, for example:

         {
           "title": "My First Blog Post",
           "content": "This is my first post.",
           "category": "Technology",
           "tags": ["Tech", "Programming"]
         }

   ---

   - View all posts

     Method: GET

     URL: http://127.0.0.1:5000/posts

     Data: none

   ---

   - View one post

     Method: GET

     URL: http://127.0.0.1:5000/posts/\<id\>

     Data: none

   ---

   - Update a post

     Method: PUT

     URL: http://127.0.0.1:5000/posts/update/\<id\>

     Data: Body > raw > JSON, with all four fields and their new values
     (same format as Create a post)

   ---

   - Delete a post

     Method: DELETE

     URL: http://127.0.0.1:5000/posts/delete/\<id\>

     Data: none

   ---

   - Search posts

     Method: GET

     URL: http://127.0.0.1:5000/posts?search=technology

     Data: none

     Replace technology with the word you want to find.
     It looks in the title, content and category.

   ---
