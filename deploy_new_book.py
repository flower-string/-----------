import shutil, os, sys
from pathlib import Path

src = Path(__file__).parent.resolve()
dst = Path(r'D:\novels\北斗星宗入职指南')

# 1. Create dir structure
subdirs = ['正文','人物','设定','大纲','情节','追踪','素材库','对标','拆文库','资料素材']
for d in subdirs:
    (dst / d).mkdir(parents=True, exist_ok=True)

# 2. Copy .reasonix
if (src / '.reasonix').exists():
    shutil.copytree(src / '.reasonix', dst / '.reasonix', dirs_exist_ok=True)
    print('[OK] .reasonix')

# 3. Copy .claude
if (src / '.claude').exists():
    shutil.copytree(src / '.claude', dst / '.claude', dirs_exist_ok=True)
    print('[OK] .claude')

# 4. Copy infrastructure
for f in ['.story-deployed','reasonix.toml','count_hanzi.py']:
    if (src / f).exists():
        shutil.copy2(src / f, dst / f)
        print(f'[OK] {f}')

# 5. Copy & customize CLAUDE.md
if (src / 'CLAUDE.md').exists():
    c = (src / 'CLAUDE.md').read_text(encoding='utf-8')
    src_str = str(src).replace('\\', '/')
    dst_str = str(dst).replace('\\', '/')
    c = c.replace(src_str, dst_str)
    c = c.replace('道友你听我解释这是科技', '北斗星宗入职指南')
    (dst / 'CLAUDE.md').write_text(c, encoding='utf-8')
    print('[OK] CLAUDE.md')

# 6. Copy writing standards
for f in ['写作规范.md','语言风格规范.md']:
    if (src / '设定' / f).exists():
        shutil.copy2(src / '设定' / f, dst / '设定' / f)
        print(f'[OK] 设定/{f}')

# 7. Create 小说元数据
meta = '''# 小说元数据

## 基本信息

- **书名：** 北斗星宗入职指南
- **作者：** 代码姬
- **类型/题材：** 修仙 / 科技 / 搞笑 / 无厘头
- **预计字数：**
- **状态：** 筹划中
- **主角：** 陆辞
- **重要配角：** 裴玉、纪萱、卫风、陶染、温知非等

## 完整简介

（待写）

## 一句话梗概

> （待写）

## 核心卖点

- 
- 
- 

## 目录结构

```
.
├── 正文/
├── 人物/
├── 设定/
├── 大纲/
├── 情节/
├── 追踪/
├── 素材库/
├── 对标/
├── 拆文库/
└── 小说元数据.md
```
'''
(dst / '小说元数据.md').write_text(meta, encoding='utf-8')
print('[OK] 小说元数据.md')

# 8. .gitkeep
for d in subdirs:
    (dst / d / '.gitkeep').touch()

# 9. README
readme = '''# 北斗星宗入职指南

**作者:** 代码姬
**题材:** 修仙/科技/搞笑/无厘头

## 可用命令

| 命令 | 功能 |
|------|------|
| /story | 工具箱主入口 |
| /写长篇 | 长篇网文写作 |
| /write-short | 短篇写作 |
| /review | 审查 |
| /deslop | 去AI味 |
| /cover | 封面生成 |
'''
(dst / 'README.md').write_text(readme, encoding='utf-8')
print('[OK] README.md')

# 10. Copy新书设定
设定_src = src / '新书设定'
if 设定_src.exists():
    (dst / '设定' / '世界观设定.md').write_text(
        (设定_src / '世界观设定.md').read_text(encoding='utf-8').replace('玄机院', '北斗星宗').replace('玄机院', '北斗星宗'),
        encoding='utf-8'
    )
    print('[OK] 世界观设定.md (已替换宗门名)')
    for f in 设定_src.glob('第*章*.txt'):
        content = f.read_text(encoding='utf-8').replace('玄机院', '北斗星宗')
        (dst / '正文' / f.name).write_text(content, encoding='utf-8')
        print(f'[OK] 正文/{f.name} (已替换宗门名)')

print()
print('新书部署完成!')
print(f'目录: {dst}')
