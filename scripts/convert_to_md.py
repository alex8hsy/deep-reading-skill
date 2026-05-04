#!/usr/bin/env python3
"""
文件格式转换脚本 - 使用 Microsoft MarkItDown 将各种文档格式转换为 Markdown

支持的输入格式：PDF, EPUB, DOCX, PPTX, XLSX, HTML, CSV, JSON, XML, ZIP 等

用法：
    python convert_to_md.py --input <输入文件路径> --output <输出Markdown文件路径>

示例：
    python convert_to_md.py --input /path/to/book.epub --output /path/to/book_content.md
    python convert_to_md.py --input /path/to/document.pdf --output /path/to/document.md
"""

import argparse
import sys
import os


def check_markitdown_installed():
    """检查 MarkItDown 是否已安装"""
    try:
        from markitdown import MarkItDown
        return True
    except ImportError:
        return False


def install_markitdown():
    """自动安装 MarkItDown"""
    import subprocess
    print("正在安装 MarkItDown...")
    try:
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "markitdown[all]", "--break-system-packages"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        print("MarkItDown 安装成功！")
        return True
    except subprocess.CalledProcessError as e:
        print(f"MarkItDown 安装失败: {e}", file=sys.stderr)
        return False


def convert_file(input_path: str, output_path: str) -> bool:
    """
    将输入文件转换为 Markdown 格式

    Args:
        input_path: 输入文件路径
        output_path: 输出 Markdown 文件路径

    Returns:
        bool: 转换是否成功
    """
    # 检查输入文件是否存在
    if not os.path.exists(input_path):
        print(f"错误: 输入文件不存在: {input_path}", file=sys.stderr)
        return False

    # 检查输入文件是否为空
    if os.path.getsize(input_path) == 0:
        print(f"错误: 输入文件为空: {input_path}", file=sys.stderr)
        return False

    # 如果输入文件已经是 Markdown 格式，直接复制
    if input_path.lower().endswith('.md'):
        import shutil
        shutil.copy2(input_path, output_path)
        print(f"输入文件已是 Markdown 格式，已复制到: {output_path}")
        return True

    # 检查并安装 MarkItDown
    if not check_markitdown_installed():
        if not install_markitdown():
            print("无法安装 MarkItDown，请手动安装: pip install 'markitdown[all]'", file=sys.stderr)
            return False

    # 执行转换
    try:
        from markitdown import MarkItDown

        md = MarkItDown(enable_plugins=False)
        result = md.convert(input_path)

        if not result or not result.text_content:
            print(f"警告: 转换结果为空，文件可能无法正常解析: {input_path}", file=sys.stderr)
            # 写入空文件以避免后续步骤出错
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write("")
            return False

        # 确保输出目录存在
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir, exist_ok=True)

        # 写入输出文件
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(result.text_content)

        # 统计信息
        content_length = len(result.text_content)
        line_count = result.text_content.count('\n') + 1
        print(f"转换成功！")
        print(f"  输入文件: {input_path}")
        print(f"  输出文件: {output_path}")
        print(f"  内容长度: {content_length:,} 字符")
        print(f"  行数: {line_count:,} 行")

        return True

    except Exception as e:
        print(f"转换失败: {type(e).__name__}: {e}", file=sys.stderr)

        # 尝试使用 CLI 方式作为后备
        return convert_via_cli(input_path, output_path)


def convert_via_cli(input_path: str, output_path: str) -> bool:
    """
    使用 MarkItDown CLI 作为后备转换方式

    Args:
        input_path: 输入文件路径
        output_path: 输出 Markdown 文件路径

    Returns:
        bool: 转换是否成功
    """
    import subprocess

    try:
        print("尝试使用 CLI 方式转换...")
        result = subprocess.run(
            ["markitdown", input_path],
            capture_output=True,
            text=True,
            timeout=120
        )

        if result.returncode != 0:
            print(f"CLI 转换失败: {result.stderr}", file=sys.stderr)
            return False

        content = result.stdout
        if not content.strip():
            print("CLI 转换结果为空", file=sys.stderr)
            return False

        # 确保输出目录存在
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir, exist_ok=True)

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)

        print(f"CLI 转换成功！输出文件: {output_path}")
        return True

    except FileNotFoundError:
        print("MarkItDown CLI 未找到", file=sys.stderr)
        return False
    except subprocess.TimeoutExpired:
        print("CLI 转换超时（120秒）", file=sys.stderr)
        return False
    except Exception as e:
        print(f"CLI 转换异常: {e}", file=sys.stderr)
        return False


def main():
    parser = argparse.ArgumentParser(
        description="使用 Microsoft MarkItDown 将各种文档格式转换为 Markdown"
    )
    parser.add_argument(
        "--input", "-i",
        required=True,
        help="输入文件路径（支持 PDF, EPUB, DOCX, PPTX, XLSX, HTML 等）"
    )
    parser.add_argument(
        "--output", "-o",
        required=True,
        help="输出 Markdown 文件路径"
    )

    args = parser.parse_args()

    success = convert_file(args.input, args.output)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
