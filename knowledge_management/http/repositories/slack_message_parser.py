import re


class SlackMessageParser:
    def parse(self, event: dict):
        print(f"=== Raw Event ===\n{event}")

        blocks = event.get("blocks", [])
        fallback_text = event.get("text", "")
        text = ""

        if blocks:
            # 全部の blocks を順番に回して text だけ抜き出す
            try:
                text_parts = []
                for block in blocks:
                    for el in block.get("elements", []):
                        if el["type"] == "rich_text_section":
                            for section_el in el.get("elements", []):
                                if section_el["type"] == "text":
                                    text_parts.append(section_el["text"])
                text = " ".join(text_parts).strip()
                if not text:
                    text = fallback_text
            except Exception as e:
                print(f"Parser error, fallback: {e}")
                text = fallback_text
        else:
            text = fallback_text

        print(f"=== Extracted Text === {text}")

        # タグ抽出
        tags = re.findall(r"#(\S+)", text)
        print(f"=== Tags === {tags}")

        # メンション除去
        text = re.sub(r"<@[A-Z0-9]+>", "", text).strip()

        # タグ除去
        text_without_tags = re.sub(r"#\S+", "", text).strip()

        # タイトルと本文
        parts = text_without_tags.split(None, 1)
        title = parts[0] if len(parts) > 0 else ""
        content = parts[1] if len(parts) > 1 else ""

        print(f"=== Title === {title}")
        print(f"=== Content === {content}")

        return title, content, tags
