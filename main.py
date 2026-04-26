from article_generator import ArticleGenerator
from article_generator.paragraph import Paragraph
from article_generator.article import Article
from langchain.chat_models import ChatOpenAI
from dotenv import load_dotenv


load_dotenv('./.env')


def ideal_usage():
    llm = ChatOpenAI(max_tokens=8000, temperature=0.7,
                     model="gpt-3.5-turbo-16k")
    article = Article(
        title="",
        paragraphs=[
            Paragraph(
                index=1,
                header="",
            ),
        ]
    )

    # Generatorに渡す
    article_generator = ArticleGenerator(llm=llm, article=article)

    # completeを呼ぶ
    article = article_generator.complete()
    print(article.to_markdown())


if __name__ == "__main__":
    ideal_usage()
