#CURD operation API 
from fastapi import FastAPI,APIRouter,HTTPException
from config import collection
from schemas import all_tasks
from models import Student
from bson.objectid import ObjectId
app = FastAPI()
router = APIRouter()


    #Read
@router.get("/get")
async def get_all_data():
    data = collection.find()
    return all_tasks(data)

    #Create
@router.post("/")
async def create_data(student:Student):
    try:
        data = collection.insert_one(dict(student))
        return {"status_code":200,"message":"success","_id":str(data.inserted_id),"data":student}

    except Exception as e:
        return HTTPException(status_code=500,detail=f"not found {e}")
    
    #update
@router.put("/{id}")
async def update_data(id:str,student:Student):
    try:
        id = ObjectId(id)
        data = collection.find_one({"_id":id})
        if not data:
            return HTTPException(status_code=404,detail="not found")
        student.dict(exclude_unset=True)
        data1 = collection.update_one({"_id":id},{"$set":dict(student)})
        return {"status_code":200,"message":"success updated","data":student}
    except Exception as e:
        return HTTPException(status_code=500,detail=f"not found {e}")
    
    
    #delete
@router.delete("/{id}")
async def delete_data(id:str):
    try:
        data = collection.find_one({"_id":ObjectId(id)})
        if not data:
            raise HTTPException(status_code=404,detail="not found")
        collection.delete_one({"_id":ObjectId(id)})
        return {"status_code":200,"message":"success deleted","data":id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"internal error: {e}")
    
    
    
app.include_router(router)






