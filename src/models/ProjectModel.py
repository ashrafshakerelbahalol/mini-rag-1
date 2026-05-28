from models.db_schemes.Project import Project

from .enums.DataBaseEnum import DataBaseEnum
from models import BaseDataModel

class ProjectModel(BaseDataModel):
    def __init__(self,db_client:object):
        super().__init__(db_client=db_client)
        self.collection= self.db_client[DataBaseEnum]
        
        
    async def create_project(self, project:Project):
        result= await self.collection.insert_one(project.dict())
        project.id= result.inserted_id
        return project
    
    async def get_project_or_create_one(self, project_id:str):
        record =await self.collection.find_one({"project_id":project_id})
        if record is None:
            project=Project(project_id=project_id)
        project= await self.creaate_project(project=project)
        return Project(**record)
    
    async def get_all_projects(self,page:int,page_size:int):
        total_documents= await self.collection.count_document({}) 
        total_pages= total_documents // page_size
        
        if total_documents % page_size > 0 :
           total_pages +=1
        curser= self.collection.find().skip((page-1)*page_size).limit(page_size)
        projects=[]
        async for document in curser:
            projects.append(Project(**document))
            
        return projects, total_pages
        