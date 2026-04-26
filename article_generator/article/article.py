import json
from typing import Union, Dict, Optional
from ..paragraph.paragraph import Paragraph


class Article:
    """the top level class for all articles."""
    paragraphs: list[Paragraph] = []
    title: Optional[str] = None
    general_constraints: list[str] = []

    def __init__(self, title: Optional[str] = None, paragraphs: list[Paragraph] = [], general_constraints: list[str] = []):
        self.title = title
        self.paragraphs = paragraphs
        self.general_constraints = general_constraints

    def __getitem__(self, key: Union[str, int]):
        """return the value of a field."""
        if isinstance(key, str):
            # search by header
            for p in self.paragraphs:
                if p.header == key:
                    return p
        elif isinstance(key, int):
            # search by index
            indexes = [p.index for p in self.paragraphs]
            if key in indexes:
                return self.paragraphs[indexes.index(key)]
            else:
                raise ValueError(f"index {key} not found.")

        else:
            raise TypeError("key must be a string or an integer.")

    def to_dict(self):
        return {
            "title": self.title,
            "paragraphs": [p.to_dict() for p in self.paragraphs]
        }

    def to_json(self):
        return json.dumps(self.to_dict(), ensure_ascii=False, indent=4)

    def to_markdown(self):
        return f'# {self.title}\n'+'\n'.join([p.to_markdown() for p in self.paragraphs])

    @staticmethod
    def from_dict(data: Dict[str, Union[str, list[Dict[str, Union[str, int]]]]]):
        title = data["title"]
        paragraphs = [Paragraph.from_dict(p) for p in data["paragraphs"]]
        return Article(title=title, paragraphs=paragraphs)
