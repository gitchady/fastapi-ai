MAX_MESSAGE_LENGTH = 4096


def split_message(text: str) -> list[str]:
    if len(text) <= MAX_MESSAGE_LENGTH:
        return [text]

    chunks: list[str] = []
    while text:
        if len(text) <= MAX_MESSAGE_LENGTH:
            chunks.append(text)
            break

        cut = text.rfind("\n", 0, MAX_MESSAGE_LENGTH)
        if cut == -1:
            cut = text.rfind(" ", 0, MAX_MESSAGE_LENGTH)
        if cut == -1:
            cut = MAX_MESSAGE_LENGTH

        chunks.append(text[:cut])
        text = text[cut:].lstrip("\n")

    return chunks


def format_review_message(
    summary: str,
    positives: list[str],
    issues: list[dict],
    improved_code: str,
    learning_task: str,
) -> str:
    lines = [f"\U0001f4dd <b>Резюме:</b>\n{summary}\n"]

    if positives:
        lines.append("\u2705 <b>Плюсы:</b>")
        for p in positives:
            lines.append(f"  \u2022 {_escape(p)}")
        lines.append("")

    if issues:
        lines.append("\u26a0\ufe0f <b>Проблемы:</b>")
        severity_emoji = {"low": "\U0001f7e2", "medium": "\U0001f7e1", "high": "\U0001f534"}
        for issue in issues:
            emoji = severity_emoji.get(issue.get("severity", "low"), "\u26ab")
            title = _escape(issue.get("title", "Без названия"))
            severity = issue.get("severity", "low")
            rec = _escape(issue.get("recommendation", ""))
            lines.append(f"  {emoji} <b>{title}</b> [{severity}]")
            lines.append(f"     {rec}")
        lines.append("")

    if improved_code:
        lines.append("\U0001f680 <b>Улучшенный код:</b>\n<pre><code class=\"language-python\">")
        lines.append(_escape(improved_code))
        lines.append("</code></pre>\n")

    if learning_task:
        lines.append(f"\U0001f3af <b>Задание для джуниора:</b>\n{_escape(learning_task)}")

    return "\n".join(lines)


def _escape(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
