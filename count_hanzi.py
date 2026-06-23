import sys
import re

def count_hanzi(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    # 只匹配汉字（CJK统一表意文字）
    hanzi = re.findall(r'[\u4e00-\u9fff]', content)
    return len(hanzi)

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('用法: python count_hanzi.py <文件路径>')
        sys.exit(1)
    count = count_hanzi(sys.argv[1])
    print(f'汉字字数: {count}')
