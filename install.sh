#!/bin/bash

# 小红书自动点击评论工具安装脚本

echo "小红书自动点击评论工具安装脚本"
echo "=================================="

# 检查Python版本
echo "检查Python版本..."
python_version=$(python3 --version 2>&1)
if [ $? -eq 0 ]; then
    echo "✅ Python已安装: $python_version"
else
    echo "❌ Python3未安装，请先安装Python3"
    exit 1
fi

# 检查pip
echo "检查pip..."
pip_version=$(pip3 --version 2>&1)
if [ $? -eq 0 ]; then
    echo "✅ pip已安装: $pip_version"
else
    echo "❌ pip3未安装，请先安装pip3"
    exit 1
fi

# 安装依赖包
echo "安装Python依赖包..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ 依赖包安装成功"
else
    echo "❌ 依赖包安装失败"
    exit 1
fi

# 检查Chrome浏览器
echo "检查Chrome浏览器..."
if command -v google-chrome &> /dev/null; then
    echo "✅ Chrome浏览器已安装"
elif command -v chromium-browser &> /dev/null; then
    echo "✅ Chromium浏览器已安装"
else
    echo "⚠️  未检测到Chrome或Chromium浏览器"
    echo "请安装Chrome浏览器以确保脚本正常运行"
fi

# 创建必要的目录
echo "创建必要目录..."
mkdir -p screenshots
mkdir -p logs

# 设置执行权限
chmod +x xiaohongshu_auto_comment.py
chmod +x xiaohongshu_auto_comment_advanced.py
chmod +x example_usage.py

echo ""
echo "安装完成！"
echo "=========="
echo "使用方法："
echo "1. 基本使用: python3 xiaohongshu_auto_comment_advanced.py"
echo "2. 查看示例: python3 example_usage.py"
echo "3. 修改配置: 编辑 config.json 文件"
echo ""
echo "注意事项："
echo "- 请确保Chrome浏览器已安装"
echo "- 首次运行会自动下载ChromeDriver"
echo "- 请遵守小红书的使用条款"
echo "- 建议在测试环境中先验证功能"