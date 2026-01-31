#!/bin/bash

# 自动化部署脚本
echo "🚀 开始部署金融情报网站..."

# 1. 生成最新内容
echo "📝 生成最新金融情报..."
python3 generate_content.py

# 2. 创建GitHub仓库（如果不存在）
if [ ! -d ".git" ]; then
    echo "🔧 初始化Git仓库..."
    git init
    git add .
    git commit -m "Initial commit: AI Financial Intelligence Website"
    
    # 创建GitHub仓库（需要用户手动在GitHub上创建）
    echo "⚠️  请在GitHub上创建一个新仓库（名称建议：yourname-financial）"
    echo "⚠️  然后运行以下命令："
    echo "git remote add origin https://github.com/yourusername/your-repo-name.git"
    echo "git push -u origin main"
else
    echo "🔄 更新现有仓库..."
    git add .
    git commit -m "Auto update: $(date)"
    git push
fi

echo "✅ 部署完成！"
echo "🌐 网站将通过GitHub Pages自动发布"
echo "💡 记得在GitHub仓库设置中启用GitHub Pages（选择main分支）"