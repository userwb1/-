from openai import OpenAI
from config import DEEPSEEK_API_KEY, DEEPSEEK_BASE_URL

# 初始化客户端
client = OpenAI(
    api_key=DEEPSEEK_API_KEY,
    base_url=DEEPSEEK_BASE_URL
)

def ask_question_full(full_text, question):
    """
    基于完整文档内容回答问题（不检索）
    :param full_text: 整个PDF提取的完整文本
    :param question: 用户问题
    :return: {"answer": str, "sources": str}
    """
    # 构建提示词，将完整文档放入上下文
    prompt = f"""你是一个专业的文档问答助手。请基于以下【完整文档内容】回答问题。

【完整文档内容】
{full_text}

【用户问题】
{question}

【回答要求】
- 严格基于上述文档内容回答，如果文档中没有相关信息，请明确说"文档中未找到相关内容"
- 回答要准确、简洁、有条理
- 如果可能，标注信息来源（如"根据第X页"或根据文档中的具体标题）
- 文档内容可能包含页码标记（例如“--- 第X页 ---”），你可以利用这些标记来定位信息

【回答】：
"""
    try:
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system", "content": "你是一个专业的文档问答助手，严格基于给定内容回答问题。"},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            max_tokens=1000  # 增加一点输出长度以容纳详细回答
        )
        answer = response.choices[0].message.content
        return {"answer": answer, "sources": "基于完整文档回答"}
    except Exception as e:
        return {"answer": f"API调用失败: {str(e)}", "sources": ""}