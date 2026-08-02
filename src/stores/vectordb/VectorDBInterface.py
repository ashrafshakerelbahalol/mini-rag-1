from abc import ABC,abstractmethod


class VectorDBInterface(ABC):
    
    @abstractmethod
    def connect(self):
        pass
    
    @abstractmethod
    def disconnect(self):
        pass
    
    @abstractmethod
    def is_collection_existed(self,collection_name:str)->bool:
        pass
    
    @abstractmethod
    def list_all_collections(self)->list:
        pass
    
    @abstractmethod
    def get_collection_info(self,collection_name:str)->str:
        pass
    
    @abstractmethod
    def delete_collection(self, collection_name:str):
        pass
    
    @abstractmethod
    def create_collection(self,collection_name:str,embedding_size:int,do_reset:bool=False):
        pass
    
    @abstractmethod
    def search_by_vector(self,collection_name:str, vector:list,limit:int):
        pass
    