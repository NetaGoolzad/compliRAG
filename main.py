from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
app = FastAPI()

items=[]
class Item(BaseModel):
   text: str= None
   is_done: bool= False

@app.get("/")
async def read_root():
    return {"message": "server is running"}

@app.post("/items/")
async def create_item(item: Item):
    items.append(item)
    return items

@app.get("/items/")
def list_items(limit : int = 10):
    return items[0:limit]

@app.get("/items/{item_id}")
async def get_items(item_id: int)-> Item:
    if item_id<len(items):
        item=items[item_id]
        return item
    else:
        raise HTTPException(status_code=404, detail="Item not found")
 