from typing import Dict, List, Optional, Union
from dataclasses import dataclass, field


@dataclass
class Resource:
    text: str = ""
    metadata: Dict[str, str] = field(default_factory=dict)

    def to_dict(self) -> dict:
        return {
            "text": self.text,
            "metadata": self.metadata
        }


class Paragraph:
    header: str
    content: Optional[str] = None
    context: str
    resources: List[Resource] = field(default_factory=list)
    index: int
    constraints: List[str]
    outline: Optional[str] = None

    def __init__(self,
                 index: int,
                 header: Optional[str] = None,
                 constraints: List[str] = [],
                 resources: List[Resource] = [],
                 content: Optional[str] = None,
                 ):

        self.index = index
        self.header = header
        self.resources = resources
        self.constraints = constraints
        self.content = content

    def add_resource(self, resource: Union[Resource, List[Resource]]) -> None:
        """add a url resource to the article.

        Args:
            url (Union[str, List[str]])

        Raises:
            TypeError: 
        """
        if isinstance(resource, Resource):
            self.resources.append(resource)
        elif isinstance(resource, list):
            self.resources.extend(resource)
        else:
            raise TypeError(
                "Invalid type. Expected Resource or List[Resource]."
            )

    def to_dict(self) -> dict:
        return {
            "index": self.index,
            "header": self.header,
            "content": self.content,
            "resources": [r.to_dict() for r in self.resources],
            "constraints": self.constraints,
            "outline": self.outline
        }

    def to_markdown(self):
        return f"## {self.header}\n{self.content}\n\n"

    @staticmethod
    def from_dict(data: dict) -> "Paragraph":
        return Paragraph(
            index=data["index"],
            header=data["header"],
            content=data["content"],
            resources=[Resource.from_dict(r) for r in data["resources"]],
            constraints=data["constraints"],
            outline=data["outline"]
        )
