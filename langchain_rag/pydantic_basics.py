from pydantic import BaseModel

class Employee(BaseModel):
    name : str
    role : str
    skills : list[str]


employee = Employee(
    name="Bharathi",
    role="Python Developer",
    skills=["Python", "Django", "DRF"]
)

print(employee)
print(employee.skills)