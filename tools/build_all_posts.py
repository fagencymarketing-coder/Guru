#!/usr/bin/env python3
"""Собирает все файлы постов из posts/ в один сводный документ."""
import re
import sys
from pathlib import Path

POSTS = Path(sys.argv[1])
OUT = Path(sys.argv[2])

# Порядок: сначала хронология работы над проектом, как в README.
ORDER = [
    ("7_posty_VK_partiya_1.md",                 "Лекция ШБ 2.5.23 — партия 1"),
    ("8_posty_VK_uglublennye.md",               "Лекция ШБ 2.5.23 — партия 2 (углублённые)"),
    ("9_posty_VK_guru_i_uchenik_BG_4_35.md",    "«А нужен ли Гуру?» (Б.-г. 4.35) — 32 поста"),
    ("13_posty_VK_guru_i_uchenik_svetskie.md",  "«А нужен ли Гуру?» (Б.-г. 4.35) — светская подборка"),
    ("10_posty_VK_intervyu_svetskie.md",        "Интервью Гуру Махараджа — светские посты"),
    ("11_posty_VK_intervyu_dop_varianty.md",    "Интервью Гуру Махараджа — дополнительные варианты"),
    ("12_posty_VK_konfliktologiya.md",          "Лекция по конфликтологии (Шри Ишопанишад)"),
    ("14_posty_VK_adzhamila_svetskie.md",       "«История жизни Аджамилы» (ШБ 6.1.50)"),
    ("15_posty_VK_kartika_mesyats.md",          "Месяц Картика (Дамодара) + лекция о Картике"),
    ("16_posty_VK_pryamoy-put-sovershenstva.md","«Прямой путь достижения совершенства жизни» (ШБ 7.6.27–30)"),
    ("17_posty_VK_sekret-uchitel-uchenik.md",   "«Секрет отношений учителя и ученика» (ШБ 11.3.22)"),
    ("18_posty_VK_sekret-vaishnavskih-obshchin.md","«Секрет построения вайшнавских общин» (ШБ 1.13.10)"),
    ("19_posty_VK_initsiatsiya-transformatsiya.md","«Инициация: трансформация сознания» (ШБ 10.13.58)"),
    ("20_posty_VK_govardhan-lila-chast-2.md",   "«Говардхан-лила, часть 2» (ШБ 10.25.23)"),
]

heading_re = re.compile(r"^(#{1,6})(\s+)(.*)$")


def demote(line, by=1):
    """Опускает уровень заголовка, не ломая код-блоки (вызывается только вне них)."""
    m = heading_re.match(line)
    if not m:
        return line
    level = min(len(m.group(1)) + by, 6)
    return "#" * level + m.group(2) + m.group(3)


def process(text):
    """Опускает все заголовки на один уровень, пропуская содержимое ``` ``` блоков."""
    out = []
    in_fence = False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            out.append(line)
            continue
        out.append(line if in_fence else demote(line))
    return "\n".join(out)


sections = []
stats = []

for fname, label in ORDER:
    path = POSTS / fname
    if not path.exists():
        print(f"ПРОПУЩЕН (нет файла): {fname}", file=sys.stderr)
        continue
    raw = path.read_text(encoding="utf-8")

    # Считаем посты: заголовки вида "## Пост ..." (вне код-блоков).
    n_posts = 0
    in_fence = False
    for line in raw.split("\n"):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence and re.match(r"^#{2,3}\s+Пост\b", line):
            n_posts += 1

    # Первый H1 файла заменяется заголовком секции; остальное опускаем на один уровень.
    lines = raw.split("\n")
    body_start = 0
    for i, line in enumerate(lines):
        if heading_re.match(line) and len(heading_re.match(line).group(1)) == 1:
            body_start = i + 1
            break
    original_title = heading_re.match(lines[body_start - 1]).group(3) if body_start else label
    body = process("\n".join(lines[body_start:])).strip("\n")

    stats.append((fname, label, n_posts))
    sections.append((fname, label, original_title, body))

total_posts = sum(s[2] for s in stats)

# --- Шапка сводного файла ---
head = []
head.append("# Все посты проекта — сводный файл")
head.append("")
head.append("Страницы и каналы Е.С. Бхакти Бхагаватамрита Кешава Свами Махараджа.")
head.append("")
head.append(f"**Всего постов в файле: {total_posts}.** Собрано из {len(sections)} рабочих файлов папки `posts/`.")
head.append("")
head.append("Это **сводная копия для удобного чтения и поиска**. Рабочие файлы остаются в `posts/` — "
            "правки лучше вносить там, а этот файл пересобирать заново.")
head.append("")
head.append("> ⚠️ **Статус.** Все цитаты имеют статус **черновик до сверки с аудио по таймкоду** "
            "(кроме отдельно отмеченных «сверено»). Пометки `[сверить: …]` означают, что элемент "
            "**не идёт в публикацию** до подтверждения. Посты, где прямо написано «не публиковать», "
            "публиковать нельзя — см. `CLAUDE.md` §5, §6 и ★ правило сомнения.")
head.append("")
head.append("> 📚 **Копирайт.** Фрагменты книг Шрилы Прабхупады — © The Bhaktivedanta Book Trust (BBT). "
            "В постах приведены только короткие фрагменты с атрибуцией; полные тексты — на vedabase.io.")
head.append("")
head.append("---")
head.append("")
head.append("## Содержание")
head.append("")
head.append("| № | Лекция / источник | Постов | Рабочий файл |")
head.append("|---|---|---|---|")
for i, (fname, label, n) in enumerate(stats, 1):
    head.append(f"| {i} | {label} | {n} | `posts/{fname}` |")
head.append(f"| | **Итого** | **{total_posts}** | |")
head.append("")

# --- Секции ---
body_parts = []
for i, (fname, label, original_title, body) in enumerate(sections, 1):
    body_parts.append("")
    body_parts.append("---")
    body_parts.append("")
    body_parts.append(f"# {i}. {label}")
    body_parts.append("")
    body_parts.append(f"*Рабочий файл: `posts/{fname}` · исходный заголовок: «{original_title}»*")
    body_parts.append("")
    body_parts.append(body)
    body_parts.append("")

OUT.write_text("\n".join(head + body_parts).rstrip("\n") + "\n", encoding="utf-8")
print(f"OK  {OUT}")
print(f"    секций: {len(sections)}, постов: {total_posts}")
for fname, label, n in stats:
    print(f"    {n:3d}  {fname}")
