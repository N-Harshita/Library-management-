from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Simple in-memory data store for the prototype
# Initialized with a couple of books for context
books_db = [
    {
        "id": "1",
        "name": "The Design of Everyday Things",
        "author": "Don Norman",
        "category": "Design",
        "available": "Yes",
        "description": "A masterpiece on cognitive engineering and user-centered design."
    },
    {
        "id": "2",
        "name": "Clean Code",
        "author": "Robert C. Martin",
        "category": "Technology",
        "available": "No",
        "description": "A handbook of agile software craftsmanship."
    }
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/books', methods=['GET'])
def get_books():
    return jsonify(books_db)

@app.route('/api/books', methods=['POST'])
def add_book():
    data = request.json
    
    # Simple validation to avoid duplicate IDs
    if any(book['id'] == data.get('id') for book in books_db):
        return jsonify({"success": False, "message": "Book ID already exists!"}), 400
        
    new_book = {
        "id": str(data.get('id')),
        "name": data.get('name'),
        "author": data.get('author'),
        "category": data.get('category'),
        "available": data.get('available'),
        "description": data.get('description', '')
    }
    books_db.append(new_book)
    return jsonify({"success": True, "message": "Book added successfully!", "book": new_book})

@app.route('/api/books/<book_id>', methods=['DELETE'])
def delete_book(book_id):
    global books_db
    initial_length = len(books_db)
    books_db = [book for book in books_db if book['id'] != str(book_id)]
    
    if len(books_db) < initial_length:
        return jsonify({"success": True, "message": f"Book ID {book_id} deleted."})
    return jsonify({"success": False, "message": "Book not found."}), 404

if __name__ == '__main__':
    app.run(debug=True)