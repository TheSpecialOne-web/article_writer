from langchain.prompts import PromptTemplate
from typing import Optional


# 目次生成用のプロンプト
_TEMPLATE_GENERATE_HEADERS_BASE = (
    "# 命令書:\n"
    "あなたはネット記事を専門にする編集者です。下記の制約条件に従って、目次を生成してください。\n"
    "JSONで生成してください。\n"
    "\n"
    "# 制約条件:\n"
    "・「出力例」の目次を参考に、記事の目次を考えること\n"
    "・ 内容は重複しないこと\n"
    "・「出力例」は出力しないこと\n"
    "\n"

)

_TEMPLATE_GENERATE_TABLE_OF_CONTENTS_TITLE = (
    "# タイトル：{title}\n"
    "\n"
)


_TEMPLATE_GENERATE_TABLE_OF_CONTENTS_WITH_HEADERS = (
    "・生成する目次には必ず次の項目を指定の位置に含めてください。\n"
    "{headers}\n"
    "\n"
)

_TEMPLATE_GENERATE_HEADERS_SUFFIX = (
    "# 出力例\n"
    """
{{
    "headers": [
        "高校生の進路選択の軸となる3つの要素",
        "やってはいけない進路選択の方法",
        "進路別の特徴とメリット・デメリット",
        "各進路の全体スケジュール",
        "「英語力+α」を身につけるなら専門学校 神田外語学院",
        "まとめ"
    ]
}}
"""
    "# 出力:\n"
)


def generate_table_of_contents_prompt(title: Optional[str], headers: Optional[str]) -> PromptTemplate:
    """return a formatted prompt for generate table of contents."""
    input_variables = []
    prompt = _TEMPLATE_GENERATE_HEADERS_BASE

    if headers:
        prompt += _TEMPLATE_GENERATE_TABLE_OF_CONTENTS_WITH_HEADERS
        input_variables.append("headers")
    if title:
        prompt += _TEMPLATE_GENERATE_TABLE_OF_CONTENTS_TITLE
        input_variables.append("title")

    prompt += _TEMPLATE_GENERATE_HEADERS_SUFFIX

    return PromptTemplate(
        template=prompt, input_variables=input_variables)


# アウトライン生成用のプロンプト
_TEMPLATE_GENERATE_OUTLINES_BASE = (
    "# 命令書:\n"
    "あなたはネット記事を専門にする編集者です。タイトルと目次をヒントに、下記の制約条件に従ってそれぞれの項目で書くべきことと、書くべきでないことをできるだけ詳しくまとめてください。\n"
    "出力はJSONです。\n"
    "\n"
)

_TEMPLATE_GENERATE_OUTLINES_CONSTRAINTS = (
    "{constraints}\n"
    "\n"

)

_TEMPLATE_GENERATE_OUTLINES_TITLE = (
    "タイトル：\n"
    "{title}\n"
    "\n"
)

_TEMPLATE_GENERATE_OUTLINES_HEADERS = (
    "出力例：\n"
    """
{{
    "outlines": [
        {{
            "header": 項目名1,
            "outline": 記述する内容、記述しない内容とその理由
        }},
        {{
            "header": 項目名2,
            "outline": 記述する内容、記述しない内容とその理由
        }}
    ]
}}
"""
    "# 目次\n"
    "{headers}\n"
    "\n"
)


_TEMPLATE_GENERATE_OUTLINES_SUFFIX = (
    "出力：\n"
)


def generate_outlines_prompt(title: Optional[str], headers: Optional[list[str]], constraints: Optional[list[str]]) -> PromptTemplate:
    """return a formatted prompt for generate outlines."""
    input_variables = []
    prompt = _TEMPLATE_GENERATE_OUTLINES_BASE

    if constraints:
        '\n'.join([f"- {c}" for c in constraints])
        prompt += _TEMPLATE_GENERATE_OUTLINES_CONSTRAINTS
        input_variables.append("constraints")
    if title:
        prompt += _TEMPLATE_GENERATE_OUTLINES_TITLE
        input_variables.append("title")
    if headers:
        '\n'.join(
            [f"- {h}" for h in headers])
        prompt += _TEMPLATE_GENERATE_OUTLINES_HEADERS
        input_variables.append("headers")

    prompt += _TEMPLATE_GENERATE_OUTLINES_SUFFIX

    return PromptTemplate(
        template=prompt, input_variables=input_variables)


# 本文生成用のプロンプト
_TEMPLATE_GENERATE_CONTENTS_BASE = (
    "# 命令書:\n"
    "あなたはネット記事を専門にするライターです。見出しなどをヒントに記事のセクションを生成してください。\n"
    "セクション名は含めず、内容だけ書いてください。\n"
    "\n"
)

_TEMPLATE_GENERATE_CONTENTS_TITLE = (
    "# タイトル:\n"
    "{title}\n"
    "\n"
)

_TEMPLATE_GENERATE_CONTENTS_HEADER = (
    "# 見出し:\n"
    "{header}\n"
    "\n"
)

_TEMPLATE_GENERATE_CONTENTS_CONSTRAINTS = (
    "下記の制約条件に従ってください。制約は出力しないでください。\n"
    "# 制約:\n"
    "{constraints}\n"
    "\n"
)

_TEMPLATE_GENERATE_CONTENTS_OUTLINE = (
    "# アウトライン:\n"
    "{outline}\n"
    "\n"
)


_TEMPLATE_GENERATE_CONTENTS_SUFFIX = (
    "# 出力:\n"
)


def generate_contents_prompt(title: Optional[str], header: Optional[str], constraints: Optional[str], outline=Optional[str]) -> PromptTemplate:
    """return a formatted prompt for generate table of contents."""
    input_variables = []
    prompt = _TEMPLATE_GENERATE_CONTENTS_BASE

    if title:
        prompt += _TEMPLATE_GENERATE_CONTENTS_TITLE
        input_variables.append("title")
    if header:
        prompt += _TEMPLATE_GENERATE_CONTENTS_HEADER
        input_variables.append("header")
    if constraints:
        prompt += _TEMPLATE_GENERATE_CONTENTS_CONSTRAINTS
        input_variables.append("constraints")
    if outline:
        prompt += _TEMPLATE_GENERATE_CONTENTS_OUTLINE
        input_variables.append("outline")
    prompt += _TEMPLATE_GENERATE_CONTENTS_SUFFIX

    return PromptTemplate(
        template=prompt, input_variables=input_variables)


# タイトル生成用のプロンプト
_TEMPLATE_GENERATE_TITLE_BASE = (
    "# 命令書:\n"
    "以下の情報を基に記事のタイトルを作ってください。\n"
    "\n"
)

_TEMPLATE_GENERATE_TITLE_PARAGRAPH_INFO = (
    "見出しとその概要:\n"
    "{header_with_info}\n"
    "\n"
)

_TEMPLATE_GENERATE_TITLE_CONSTRAINT = (
    "記事を書く際の条件:\n"
    "{general_constraint}\n"
    "\n"
)

_TEMPLATE_GENERATE_TITLE_SUFFIX = (
    "# 出力:\n"
)


def generate_title_prompt(header_with_info: Optional[str], general_constraint: Optional[str]):
    """return a formatted prompt for generate title."""
    input_variables = []
    prompt = _TEMPLATE_GENERATE_TITLE_BASE

    if header_with_info:
        prompt += _TEMPLATE_GENERATE_TITLE_PARAGRAPH_INFO
        input_variables.append("header_with_info")
    if general_constraint:
        prompt += _TEMPLATE_GENERATE_TITLE_CONSTRAINT
        input_variables.append("general_constraint")

    prompt += _TEMPLATE_GENERATE_TITLE_SUFFIX

    return PromptTemplate(
        template=prompt, input_variables=input_variables)


_TEMPLATE_CRITICIZE = (
    "# 命令書\n"
    "記事の内容を読み、矛盾点や読みにくい点を読者視点で指摘してください。JSONでお願いします。\n"
    "\n"
    "# 記事の内容\n"
    "{content}\n"
    "\n"
    "# 制約条件\n"
    "- JSONのlineは与えられた記事の指摘したい行の番号です。\n"
    "# 出力例\n"
    """{{
    "comments": [
        {{
            "line": 1,
            "comment": "内容が誇張されすぎています。"
        }}
    ]
}}
"""
    "\n"
    "# 出力:\n"
)

CRITICIZE_TEMPLATE = PromptTemplate(
    template=_TEMPLATE_CRITICIZE, input_variables=["content"])
