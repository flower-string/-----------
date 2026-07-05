#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
新书一键部署脚本 (Python版)
Windows/Mac/Linux 通用
用法: python new-book.py <新书目录名>
示例: python new-book.py "修仙之我有一间工厂"
"""

import os
import sys
import shutil
from pathlib import Path

# ---------- 颜色 ----------
GREEN = '\033[0;32m'
YELLOW = '\033[1;33m'
CYAN = '\033[0;36m'
RED = '\033[0;31m'
NC = '\033[0m'


def color(text, code):
    if os.name == 'nt':  # Windows不支持ANSI时
        return text
    return f'{code}{text}{NC}'


def main():
    if len(sys.argv) < 2:
        print(f'{color("用法: python new-book.py <新书目录名>", RED)}')
        print(f'  示例: python new-book.py "修仙之我有一间工厂"')
        sys.exit(1)

    new_book_name = sys.argv[1]
    script_dir = Path(__file__).parent.resolve()

    print(color('========================================', CYAN))
    print(color('   新书一键部署                        ', CYAN))
    print(color('========================================', CYAN))
    print()
    print(f'模板来源: {color(str(script_dir), YELLOW)}')
    print(f'新书目录: {color(new_book_name, YELLOW)}')
    print()

    # ---------- 确认 ----------
    confirm = input(f'确认部署到「{new_book_name}」? (y/n): ')
    if confirm.lower() != 'y':
        print(color('已取消', YELLOW))
        sys.exit(0)

    # ---------- 收集信息 ----------
    print()
    print(color('--- 新书基本信息 ---', CYAN))
    book_title = input('书名: ').strip()
    author_name = input('作者笔名: ').strip()
    genre = input('题材/类型 (如: 修仙/穿越/系统/科技/搞笑): ').strip()
    print()

    new_dir = Path(new_book_name)
    if not new_dir.is_absolute():
        new_dir = Path.cwd() / new_book_name

    # ---------- 1. 创建目录 ----------
    print(color('[1/10] 创建目录结构...', YELLOW))
    subdirs = ['正文', '人物', '设定', '大纲', '情节', '追踪', '素材库', '对标', '拆文库', '资料素材']
    for d in subdirs:
        (new_dir / d).mkdir(parents=True, exist_ok=True)
    print(f'  {color("✓", GREEN)} 目录已创建 ({new_dir})')

    # ---------- 2. 复制 .reasonix/ ----------
    print(color('[2/10] 复制 Skill 系统...', YELLOW))
    src_reasonix = script_dir / '.reasonix'
    if src_reasonix.exists():
        shutil.copytree(src_reasonix, new_dir / '.reasonix', dirs_exist_ok=True)
        skill_count = len(list((new_dir / '.reasonix' / 'skills').iterdir())) if (new_dir / '.reasonix' / 'skills').exists() else 0
        print(f'  {color("✓", GREEN)} .reasonix/ ({skill_count} skills)')
    else:
        print(f'  {color("⚠ 未找到 .reasonix/，跳过", YELLOW)}')

    # ---------- 3. 复制 .claude/ ----------
    print(color('[3/10] 复制 Agent/Hook/Rule 系统...', YELLOW))
    src_claude = script_dir / '.claude'
    if src_claude.exists():
        shutil.copytree(src_claude, new_dir / '.claude', dirs_exist_ok=True)
        agents = len(list((new_dir / '.claude' / 'agents').iterdir())) if (new_dir / '.claude' / 'agents').exists() else 0
        hooks = len(list((new_dir / '.claude' / 'hooks').glob('*.sh'))) if (new_dir / '.claude' / 'hooks').exists() else 0
        rules = len(list((new_dir / '.claude' / 'rules').iterdir())) if (new_dir / '.claude' / 'rules').exists() else 0
        print(f'  {color("✓", GREEN)} .claude/ ({agents} agents, {hooks} hooks, {rules} rules)')
    else:
        print(f'  {color("⚠ 未找到 .claude/，跳过", YELLOW)}')

    # ---------- 4. 复制基础设施 ----------
    print(color('[4/10] 复制基础设施文件...', YELLOW))
    for f in ['.story-deployed', 'reasonix.toml']:
        src = script_dir / f
        if src.exists():
            shutil.copy2(src, new_dir / f)
            print(f'  {color("✓", GREEN)} {f}')
    if not (script_dir / '.story-deployed').exists() and not (script_dir / 'reasonix.toml').exists():
        print(f'  {color("⚠ 未找到额外基础设施文件", YELLOW)}')

    # ---------- 5. 配置 CLAUDE.md ----------
    print(color('[5/10] 配置 CLAUDE.md...', YELLOW))
    src_claude_md = script_dir / 'CLAUDE.md'
    if src_claude_md.exists():
        content = src_claude_md.read_text(encoding='utf-8')
        # 替换项目路径
        old_path = str(script_dir).replace('\\', '/')
        new_path = str(new_dir).replace('\\', '/')
        content = content.replace(old_path, new_path)
        # 替换书名为新书名
        content = content.replace('道友你听我解释这是科技', book_title)
        (new_dir / 'CLAUDE.md').write_text(content, encoding='utf-8')
        print(f'  {color("✓", GREEN)} CLAUDE.md 已配置')
    else:
        print(f'  {color("⚠ 未找到 CLAUDE.md，跳过", YELLOW)}')

    # ---------- 6. 复制写作规范 ----------
    print(color('[6/10] 配置写作规范...', YELLOW))
    for f in ['写作规范.md', '语言风格规范.md']:
        src = script_dir / '设定' / f
        if src.exists():
            shutil.copy2(src, new_dir / '设定' / f)
            print(f'  {color("✓", GREEN)} 设定/{f}')
    print(f'  {color("📝 记得修改 设定/写作规范.md 和 设定/语言风格规范.md 中的角色描述为新书角色", YELLOW)}')

    # ---------- 7. 创建小说元数据 ----------
    print(color('[7/10] 创建小说元数据模板...', YELLOW))
    meta = f"""# 小说元数据

## 基本信息

- **书名：** {book_title}
- **作者：** {author_name}
- **类型/题材：** {genre}
- **预计字数：**
- **状态：** 筹划中
- **主角：** （待定）
- **重要配角：** （待定）

## 完整简介

（待写）

## 一句话梗概

> （待写）

## 核心卖点

- 
- 
- 

## 目标读者

- 
- 

## 目录结构

```
.
├── 正文/          # 小说正文章节
├── 人物/          # 角色档案
├── 设定/          # 世界观、规则、背景
├── 情节/          # 大纲、分卷、章节规划
├── 追踪/          # 写作上下文、伏笔
├── 素材库/        # 情节模块
├── 对标/          # 对标书分析
├── 拆文库/        # 拆文分析
├── 资料素材/      # 参考资料
└── 小说元数据.md  # 本文件
```
"""
    (new_dir / '小说元数据.md').write_text(meta, encoding='utf-8')
    print(f'  {color("✓", GREEN)} 小说元数据.md 已创建')

    # ---------- 8. 初始化空目录 ----------
    print(color('[8/10] 初始化空目录...', YELLOW))
    for d in subdirs:
        gitkeep = new_dir / d / '.gitkeep'
        gitkeep.touch()
    print(f'  {color("✓", GREEN)} 空目录已初始化')

    # ---------- 9. 复制辅助工具 ----------
    print(color('[9/10] 复制辅助工具...', YELLOW))
    src_count = script_dir / 'count_hanzi.py'
    if src_count.exists():
        shutil.copy2(src_count, new_dir / 'count_hanzi.py')
        print(f'  {color("✓", GREEN)} count_hanzi.py (字数统计)')

    # ---------- 10. 创建 README ----------
    print(color('[10/10] 创建项目说明...', YELLOW))
    readme = f"""# {book_title}

**作者:** {author_name}
**题材:** {genre}

## 项目结构

```
├── 正文/          # 小说正文章节
├── 人物/          # 角色档案
├── 设定/          # 世界观、规则、背景
├── 大纲/          # 卷纲、细纲
├── 情节/          # 情节灵感
├── 追踪/          # 上下文、伏笔、时间线
├── 素材库/        # 情节模块、素材
├── 对标/          # 对标书分析
├── 拆文库/        # 拆文分析
├── 资料素材/      # 参考资料
├── .reasonix/     # Reasonix Skill 系统
├── .claude/       # Claude Agent/Hook/Rule 配置
├── CLAUDE.md      # 协作规则
├── 小说元数据.md  # 项目元数据
└── README.md      # 本文件
```

## 可用命令

| 命令 | 功能 |
|------|------|
| /story | 工具箱主入口 |
| /写长篇 | 长篇网文写作 |
| /写短篇 | 短篇网文写作 |
| /审查 | 多视角审查 |
| /去AI味 | 去除 AI 痕迹 |
| /封面 | 生成封面 |
| /world-building | 世界观构建 |
| /pace-planner | 爽点节奏规划 |
"""
    (new_dir / 'README.md').write_text(readme, encoding='utf-8')
    print(f'  {color("✓", GREEN)} README.md 已创建')

    # ---------- 完成 ----------
    print()
    print(color('========================================', GREEN))
    print(color('  部署完成!                             ', GREEN))
    print(color('========================================', GREEN))
    print()
    print(f'新书目录: {color(str(new_dir), CYAN)}')
    print(f'书名:     {color(book_title, YELLOW)}')
    print(f'作者:     {color(author_name, YELLOW)}')
    print()
    print(color('接下来:', YELLOW))
    print(f'  1. cd {new_book_name}')
    print(f'  2. 修改 设定/写作规范.md 中的角色描述')
    print(f'  3. 修改 设定/语言风格规范.md 中的角色范例')
    print(f'  4. 打开 CLAUDE.md 开始写作')
    print()
    print(color('祝写作顺利!', CYAN))


if __name__ == '__main__':
    main()
