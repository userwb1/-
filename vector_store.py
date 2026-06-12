import numpy as np
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class SimpleVectorStore:
    def __init__(self, chunks):
        self.chunks = chunks
        self.vectorizer = TfidfVectorizer(
            max_features=1000,
            stop_words=None,
            token_pattern=r"(?u)\b\w+\b"
        )
        self.vectors = self.vectorizer.fit_transform(chunks)
    
    def similarity_search(self, query, k=3):
        def preprocess_query(q):
            num_map = {'1':'一', '2':'二', '3':'三', '4':'四', '5':'五',
                       '6':'六', '7':'七', '8':'八', '9':'九', '0':'零'}
            for eng, chn in num_map.items():
                q = q.replace(eng, chn)
            return q
        
        processed_query = preprocess_query(query)
        print(f"[DEBUG] 原始查询: {query} -> 处理后: {processed_query}")
        
        query_vec = self.vectorizer.transform([processed_query])
        scores = cosine_similarity(query_vec, self.vectors).flatten()
        top_indices = np.argsort(scores)[-k:][::-1]
        results = []
        for idx in top_indices:
            results.append({
                "page_content": self.chunks[idx],
                "metadata": {"score": float(scores[idx])}
            })
        return results

def create_vector_store(text):
    """按页面分割，并将页码转为中文数字，保留页码标记"""
    num_to_chinese = {
        '1': '一', '2': '二', '3': '三', '4': '四', '5': '五',
        '6': '六', '7': '七', '8': '八', '9': '九', '0': '零'
    }
    def to_chinese(num_str):
        return ''.join(num_to_chinese.get(ch, ch) for ch in num_str)
    
    pattern = r'(---\s*第(\d+)页\s*---)'
    splits = re.split(pattern, text)
    chunks = []
    for i in range(1, len(splits), 3):
        marker = splits[i]
        page_num = splits[i+1]
        content = splits[i+2] if i+2 < len(splits) else ''
        if content.strip():
            chinese_page = to_chinese(page_num)
            new_marker = f"--- 第{chinese_page}页 ---"
            full_chunk = f"{new_marker}\n{content.strip()}"
            chunks.append(full_chunk)
    
    print(f"文档被分割为 {len(chunks)} 个页面块")
    if chunks:
        print(f"第一个块开头: {chunks[0][:150]}")
        if len(chunks) > 1:
            print(f"第二个块开头: {chunks[1][:150]}")
    
    vector_store = SimpleVectorStore(chunks)
    return vector_store

def get_retriever(vector_store, k=5):
    def retriever(query):
        return vector_store.similarity_search(query, k=k)
    return retriever