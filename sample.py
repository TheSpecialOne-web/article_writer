from article_generator import ArticleGenerator
from article_generator.paragraph import Paragraph
from article_generator.article import Article
from langchain.chat_models import ChatOpenAI
from dotenv import load_dotenv
import langchain.chains
import json
import os

from langchain import OpenAI

load_dotenv('./.env')


def ideal_usage():
    llm = ChatOpenAI(max_tokens=8000, temperature=0.7,
                     model="gpt-3.5-turbo-16k")
    # 記事を書けるだけ書く
    # TODO: もうちょい文脈を考慮して、同じことを書かせないようにする

    article = Article(
        title="",
        general_constraints=[
            "GPT3.5-turbo-0613とGPT3.5-turbo-0613-16kが追加された",
            "調査結果として、GPT3.5-turbo-0613 > GPT3.5-turbo-0613-16k > Azure OpenAI > GPT3.5-turbo-0301 の順でレスポンスが早かった",
            "内容はプロ驚き屋になりきって書く。つまり、めちゃくちゃ内容を誇張して、神とかヤバ過ぎとかの単語を使いまくる。"
        ],
        paragraphs=[
            Paragraph(
                index=1,
                header="はじめに",
                constraints=[
                    "ChatGPT4だけではなくGPT3ファミリーも進化したことを強調する"
                ]
            ),
            Paragraph(
                index=2,
                header="スピードテスト",
                constraints=[
                    "調査結果を書く。GPT3.5-turbo-0613が最も早かった。"
                ]
            ),
            Paragraph(
                index=3,
                header="まとめ"
            )
        ]
    )

    article_generator = ArticleGenerator(llm=llm, article=article)
    article = article_generator.complete()
    print(article_generator.criticize(article))


if __name__ == "__main__":
    ideal_usage()
