from ..article import Article
from ..paragraph import Paragraph
from .prompts import generate_table_of_contents_prompt, generate_contents_prompt, generate_outlines_prompt, generate_title_prompt, CRITICIZE_TEMPLATE
from typing import List, Union, Dict, Optional
from langchain.chains import LLMChain
from langchain.llms.base import BaseLLM
from langchain.chains.summarize import load_summarize_chain
from langchain.vectorstores import VectorStore
from langchain.docstore.document import Document
from langchain.text_splitter import CharacterTextSplitter
import copy
import json


class ArticleGenerator:
    target_audiences: List[str] = []

    def __init__(self, llm: BaseLLM, article: Optional[Article] = Article(), style: Optional[str] = None, vector_store: Optional[VectorStore] = None, verbose: bool = True):
        self.llm = llm
        self.style = style
        self.vector_store = vector_store
        self.verbose = verbose
        self.article = article

    def add_target_audience(self, target: Union[str, List[str]]) -> None:
        """add target audiences to the article.
        Args:
            target (Union[str, List[str]])
        Raises:
            TypeError: 

        example input:
        ペルソナ: 40歳の男性実業家
        課題: 複数の事業を所有しており、相続税の計算やビジネスの継承に関する課題を抱えています        
        """
        # TODO: ペルソナを使用するようにする
        if isinstance(target, str):
            self.target_audiences.append(target)
        elif isinstance(target, list):
            self.target_audiences.extend(target)
        else:
            raise TypeError(
                "Invalid resource type. Expected str or List[str].")

    def generate_title(self, article: Article) -> str:
        headers = [p.header for p in article.paragraphs]
        outlines = [p.outline for p in article.paragraphs]
        constraints = [p.constraints for p in article.paragraphs]
        general_constraints = article.general_constraints
        if not (headers and outlines and constraints and general_constraints):
            raise ValueError(
                "headers or outlines must be given before generating title.")

        paragraph_information = []
        for p in article.paragraphs:
            header = p.header
            outline = p.outline
            constraints = p.constraints
            paragraph_information.append(
                {"header": header, "outline": outline, "constraints": constraints})
        header_with_info = json.dumps(
            paragraph_information, ensure_ascii=False)
        prompt = generate_title_prompt(
            header_with_info=header_with_info, general_constraint=general_constraints)
        chain = LLMChain(
            llm=self.llm, prompt=prompt, verbose=self.verbose)
        result = chain.run(header_with_info=header_with_info,
                           general_constraint=general_constraints)
        return result

    def generate_table_of_contents(self, article: Article) -> List[str]:
        if not (article.title or article.paragraphs):
            raise ValueError(
                "title or contents must be given before generating table of contents.")
        title = article.title
        headers = '\n'.join(
            [f"- {p.index}."+p.header for p in article.paragraphs]) if article.paragraphs else None
        prompt = generate_table_of_contents_prompt(
            title=title, headers=headers)
        chain = LLMChain(
            llm=self.llm, prompt=prompt, verbose=self.verbose)
        result = chain.run(title=title, headers=headers)
        return self._parse_table_of_contents(result)

    def generate_outlines(self, article: Article) -> List[str]:
        if not (article.title or article.paragraphs):
            raise ValueError(
                "title or contents must be given before generating outlines.")
        title = article.title
        headers = [p.header for p in article.paragraphs]
        headers = '\n'.join(
            [f"{p.index}."+p.header for p in article.paragraphs]) if article.paragraphs else None
        constraints = '\n'.join(
            [f"- {c}" for c in article.general_constraints])
        prompt = generate_outlines_prompt(
            title=title, headers=headers, constraints=article.general_constraints)
        chain = LLMChain(
            llm=self.llm, prompt=prompt, verbose=self.verbose)
        result = chain.run(title=title, headers=headers,
                           constraints=constraints)
        return self._parse_outlines(result)

    def _parse_outlines(self, text: str) -> List[Dict[str, str]]:
        data = json.loads(text)
        return [d["outline"] for d in data["outlines"]]

    def generate_contents(self, article: Article) -> str:
        contents = []
        for paragraph in article.paragraphs:
            if paragraph.content:
                contents.append(paragraph.content)
                continue
            header = paragraph.header
            outline = paragraph.outline
            prompt = generate_contents_prompt(title=article.title,
                                              header=header, constraints=paragraph.constraints, outline=outline)
            chain = LLMChain(
                llm=self.llm, prompt=prompt, verbose=self.verbose)

            constraints = '\n'.join(
                [f"- {c}" for c in paragraph.constraints])
            result = chain.run(title=article.title,
                               header=header, constraints=constraints, outline=outline)
            contents.append(result)
        return contents

    def _summarize(self, text: str) -> str:
        """return a summarized text."""
        chain = load_summarize_chain(llm=self.llm, chain_type="map_reduce")
        splitter = CharacterTextSplitter(chunk_size=300, separator="\n")
        texts = splitter.split_text(text)
        docs = [Document(page_content=t) for t in texts]
        return chain.run(docs)

    def _parse_table_of_contents(self, text: str) -> List[str]:
        """return a list of headers."""
        data = json.loads(text)
        return data["headers"]

    def complete(self) -> Article:
        """complete article."""

        # complete table of contents
        article = copy.deepcopy(self.article)
        table_of_contents = self.generate_table_of_contents(article)
        indexes = [p.index for p in article.paragraphs]
        for i, header in enumerate(table_of_contents):
            if i+1 in indexes:
                pass
            else:
                article.paragraphs.append(
                    Paragraph(index=i+1, header=header))

        # generate outlines
        outlines = self.generate_outlines(article)
        for i, outline in enumerate(outlines):
            article[i+1].outline = outline
        # complete contents
        contents = self.generate_contents(article)
        for i, content in enumerate(contents):
            article[i+1].content = content

        # complete title
        if not article.title:
            title = self.generate_title(article)
            article.title = title

        return article

    def criticize(self, article: Article) -> str:
        """return a list of criticisms."""
        chain = LLMChain(prompt=CRITICIZE_TEMPLATE,
                         llm=self.llm, verbose=self.verbose)
        output = ""
        for p in article.paragraphs:
            res = chain.run(content=p.content)
            criticisms = json.loads(res)
            output += p.to_markdown()
            for comment in criticisms["comments"]:
                line = comment["line"]
                comment = comment["comment"]
                output += f">>Line{line}: {comment}\n"

        return output
