# 📚 基于RAG的私有文档智能问答系统

## 项目简介
本项目实现了一个基于检索增强生成（RAG）架构的文档问答系统。用户上传PDF文档后，可以针对文档内容进行自然语言提问，系统会从文档中检索相关信息并生成准确、可溯源的回答。

## 技术栈
- Python
- Streamlit（Web界面）
- PyMuPDF + PaddleOCR（PDF解析与图片OCR）
- Scikit-learn（TF-IDF向量化 + 余弦相似度检索）
- DeepSeek API（大语言模型）

## 主要功能
- 支持上传PDF文件，自动提取文字和图片中的文字
- 基于全文或检索模式回答问题
- 回答附带来源引用（页码/片段）
- 多轮对话历史记录

## 快速开始

### 1. 克隆仓库
```bash
git clone https://github.com/userwb1/deepseek-rag-project.git
cd deepseek-rag-project