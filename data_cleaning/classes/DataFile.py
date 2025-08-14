import os

class DataFile:
    def __init__(self, 
                 path: str, 
                 cols_indxs_drop: list[int]=[],
                 cols_types: dict[str:str]={}
                 ):
        self.path = path
        self.cols_indxs_drop = cols_indxs_drop
        self.cols_types = cols_types
        self.file_type = self.get_file_type()

    def __repr__(self):
        return f"FILE(path='{self.path}', cols_indxs_drop={self.cols_indxs_drop}), file_type={self.file_type}"
    
    def get_file_type(self) -> str:
        _, ext = os.path.splitext(self.path)
        return ext.lstrip('.').lower()