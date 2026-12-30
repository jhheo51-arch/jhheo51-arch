"""featured.json 내용으로 README의 대표 프로젝트 표를 다시 만듭니다."""
import json
import re

START, END = "<!-- featured:start -->", "<!-- featured:end -->"


def cell(text):
    return text.replace("|", "\\|").replace("\n", " ")


items = json.load(open("featured.json", encoding="utf-8"))
rows = ["| 프로젝트 | 질문 | 내용 | 바로가기 |", "|---|---|---|---|"]
for item in items:
    links = f"[{cell(item['link_label'])}]({item['site_url']})"
    if item.get("github_url"):
        links += f" · [GitHub]({item['github_url']})"
    rows.append(f"| **{cell(item['title'])}** | {cell(item['question'])} | {cell(item['summary'])} | {links} |")
block = "\n".join([START, "## 대표 프로젝트", "", *rows, END])

readme = open("README.md", encoding="utf-8", newline="").read()
if START in readme:
    readme = re.sub(f"{START}.*?{END}", lambda _: block, readme, flags=re.S)
else:
    assert "## 작업 지도" in readme, "README에 '## 작업 지도' 제목이 없습니다"
    readme = readme.replace("## 작업 지도", block + "\n\n## 작업 지도", 1)
open("README.md", "w", encoding="utf-8", newline="").write(readme)
