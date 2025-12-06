def individual_data(student):
    return {
        "id":str(student["_id"]),
        "name":student["name"],
        "age":student["age"],
        "salary":student["salary"],
        "address":student["address"]
    }
    
def all_tasks(students):
    return [individual_data(student) for student in students]

