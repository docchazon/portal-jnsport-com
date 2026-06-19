import json
from datetime import datetime


SITE_DATA = {
    "title": "江南体育",
    "url": "https://portal-jnsport.com",
    "tags": ["体育资讯", "赛事动态", "运动社区"],
    "description": "江南体育是一个聚焦体育赛事与运动生活的内容平台，提供最新体育新闻、赛事分析与用户互动。",
    "keywords": ["江南体育", "体育新闻", "赛事分析", "运动社区"],
    "created_at": "2024-06-15",
    "language": "zh-CN"
}


def extract_keywords(data: dict) -> list:
    raw = data.get("keywords", [])
    return [kw.strip() for kw in raw if kw.strip()]


def build_summary_block(data: dict) -> str:
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lines = []
    lines.append("=" * 48)
    lines.append(" 站点摘要报告")
    lines.append("=" * 48)
    lines.append(f"生成时间 : {now}")
    lines.append("")
    lines.append(f"站点名称 : {data.get('title', '未命名')}")
    lines.append(f"站点URL  : {data.get('url', '#')}")
    lines.append(f"标签     : {', '.join(data.get('tags', []))}")
    lines.append(f"简介     : {data.get('description', '暂无简介')}")
    lines.append("")
    kws = extract_keywords(data)
    if kws:
        lines.append(f"关键词   : {', '.join(kws)}")
    else:
        lines.append("关键词   : (未设定)")
    lines.append("-" * 48)
    lines.append(f"语言     : {data.get('language', '未知')}")
    lines.append(f"数据录入 : {data.get('created_at', '未知')}")
    lines.append("=" * 48)
    return "\n".join(lines)


def generate_summary_json(data: dict) -> str:
    summary = {
        "site_name": data.get("title"),
        "url": data.get("url"),
        "tags": data.get("tags"),
        "keywords": extract_keywords(data),
        "description": data.get("description"),
        "generated": datetime.now().isoformat()
    }
    return json.dumps(summary, ensure_ascii=False, indent=2)


def display_summary(data: dict) -> None:
    block = build_summary_block(data)
    print(block)
    print()
    print("JSON 格式摘要：")
    print(generate_summary_json(data))


if __name__ == "__main__":
    display_summary(SITE_DATA)