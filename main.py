from fastapi import FastAPI, Response
from starlette.status import HTTP_200_OK, HTTP_204_NO_CONTENT, HTTP_201_CREATED
from model.user_connection import UserConnection
from schema.user_schema import UserSchema

app = FastAPI()
conn = UserConnection()

@app.get("/, status_code=HTTP_200_Ok")
def root():
    items = []
    for data in conn.read_all():
        dictionary = {}
        dictionary["id"] = data[0]
        dictionary["name"] = data[1]
        dictionary["phone"] = data[2]
        items.append(dictionary)
    return items

@app.get("/api/user/{id}", status_code=HTTP_200_OK)
def get_one(id: str):
    dictionary ={}
    data = conn.read_one(id)
    dictionary["id"] = data[0]
    dictionary["name"] = data[1]
    dictionary["phone"] = data[2]
    return dictionary

@app.post("/api/insert")
def insert(user_data : UserSchema):
    data = user_data.dict()
    data.pop("id")
    print(data)
    conn.write(data)
    return Response(status_code=HTTP_201_CREATED)

@app.put("/api/update/{id}", status_code=HTTP_204_NO_CONTENT)
def update(id: str, user_data : UserSchema):
    data = user_data.dict()
    data["id"] = id 
    conn.update(data)
    return Response(status_code=HTTP_204_NO_CONTENT)

@app.delete("/api/delete/{id}", status_code=HTTP_204_NO_CONTENT)
def delete(id: str):
    conn.delete(id)
    return Response(status_code=HTTP_204_NO_CONTENT)