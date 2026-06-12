import streamlit as st
from pdf_loader import extract_text_from_pdf
from qa_engine import ask_question_full

st.set_page_config(page_title="DeepSeek 文档问答助手", layout="wide")

st.title("🤖 DeepSeek 智能文档问答系统（全文档模式）")
st.caption("上传PDF文档，问我任何关于文档的问题，系统将基于全文回答")

# 初始化 session_state
if "full_doc_text" not in st.session_state:
    st.session_state.full_doc_text = None
if "messages" not in st.session_state:
    st.session_state.messages = []

# 侧边栏：文档上传
with st.sidebar:
    st.header("📄 1. 上传文档")
    uploaded_file = st.file_uploader("选择PDF文件", type=["pdf"])
    
    if uploaded_file is not None:
        # 保存临时文件
        with open("temp.pdf", "wb") as f:
            f.write(uploaded_file.getbuffer())
        
        with st.spinner("正在解析文档..."):
            # 提取文本
            text = extract_text_from_pdf("temp.pdf")
            st.session_state.full_doc_text = text
            st.success(f"✅ 文档已加载，共 {len(text)} 个字符")
            
            # 可选：显示文档预览
            with st.expander("文档预览（前500字符）"):
                st.text(text[:500] + "...")
    
    st.divider()
    st.caption("💡 提示：本模式使用整个文档作为上下文，无需检索，回答更准确。")

# 主区域：对话界面
st.header("💬 2. 开始提问")

# 显示历史消息
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if "sources" in msg and msg["sources"]:
            with st.expander("📚 信息来源"):
                st.write(msg["sources"])

# 输入框
if prompt := st.chat_input("输入你的问题..."):
    # 检查是否已上传文档
    if st.session_state.full_doc_text is None:
        st.warning("请先在左侧上传PDF文档")
        st.stop()
    
    # 显示用户问题
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # 获取回答
    with st.chat_message("assistant"):
        with st.spinner("DeepSeek 正在阅读全文并思考中..."):
            result = ask_question_full(st.session_state.full_doc_text, prompt)
            st.markdown(result["answer"])
            if result["sources"]:
                with st.expander("📚 信息来源"):
                    st.write(result["sources"])
    
    st.session_state.messages.append({
        "role": "assistant",
        "content": result["answer"],
        "sources": result["sources"]
    })