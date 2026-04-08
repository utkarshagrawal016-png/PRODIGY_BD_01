from flask import Flask , request, jsonify, render_template
import uuid
from datetime import datetime, UTC
from pymongo import MongoClient
from bson import ObjectId

client = MongoClient("mongodb+srv://utkarshagrawal016_db_user:Madhav%402007@cluster0.yquvvcd.mongodb.net/?appName=Cluster0")
db = client["utkarshagrawal016_user_db"]          # database name
collection = db["users"]       # collection name

app= Flask(__name__)

# In Memory Storage
# users = {}

@app.route('/')
def home():
    return render_template('index.html')

# CREATE user
@app.route('/users', methods = ['POST'])
def create_user():

    data = request.get_json()
    user_id = str(uuid.uuid4())

    if not data:
        return jsonify({"error": "No data provided"}), 400

    name = data.get("name")
    email = data.get("email")
    age = data.get("age")

    if not name or not email or not age:
        return jsonify({"error": "All fields are required"}), 400

    if "@" not in email:
        return jsonify({"error": "Invalid email"}), 400
    
    existing = collection.find_one({"email": data["email"]})
    if existing:
        return jsonify({"success": False, "message": "Email already exists"}), 400
    user = {
        "id" : user_id,
        "name": data.get("name"),
        "email": data.get("email"),
        "age" : data.get("age"),
        "created_at": datetime.now(UTC)
    }

    result = collection.insert_one(user)
    user["_id"] = str(result.inserted_id)

    return jsonify({
        "success": True,
        "message": "User created successfully",
        "data": user
    }), 201

# Read all users
@app.route('/users', methods=['GET'])
def get_users():
    users = []
    
    for user in list(collection.find().sort("created_at", -1)):
        user["_id"] = str(user["_id"])
        users.append(user)

    return jsonify(users)


# READ single user
@app.route('/users/<id>', methods=['GET'])
def get_user(id):
    user = collection.find_one({"_id": ObjectId(id)})

    if not user:
        return jsonify({
            "success": False,
            "message": "User not found"
        }), 404

    user["_id"] = str(user["_id"])
    return jsonify(user)

# UPDATE user
@app.route('/users/<id>', methods=['PUT'])
def update_user(id):
    data = request.get_json()

    collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": data}
    )

    return jsonify({
        "success": True,
        "message": "User updated successfully",
    }), 201
   

# DELETE user
@app.route('/users/<id>', methods=['DELETE'])    
def delete_user(id):
   collection.delete_one({"_id": ObjectId(id)})
   return jsonify({
       "success": True,
       "message": "User deleted"
    }), 201

if __name__ == '__main__':
    app.run(debug=True)