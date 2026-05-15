import streamlit as st
from internetarchive import search_items, get_item

# --- ページ設定 ---
st.set_page_config(
    page_title="Digital Archive Explorer",
    page_icon="📽️",
    layout="wide"
)

# --- サイドバー：検索条件 ---
st.sidebar.title("🔍 検索設定")
media_type = st.sidebar.selectbox(
    "メディア形式",
    ["movies", "texts", "image", "audio"],
    index=0
)
max_results = st.sidebar.slider("取得件数", 5, 50, 10)

# --- メインエリア ---
st.title("🏛️ Digital Archive Explorer")
st.markdown(f"**{media_type}** カテゴリからアーカイブ情報を抽出します。")

# 検索入力
query = st.text_input("キーワードを入力（例: ukiyoe, charade, Utamaro）", "")

if query:
    with st.spinner("アーカイブを探索中..."):
        # IA用のクエリ作成
        search_query = f"{query} AND mediatype:{media_type}"
        results = search_items(search_query, max_results=max_results)
        
        # 結果を表示するためのグリッド
        cols = st.columns(2)
        
        for i, result in enumerate(results):
            item_id = result['identifier']
            item = get_item(item_id)
            metadata = item.metadata
            
            # カラムを交互に使用
            with cols[i % 2]:
                with st.container(border=True):
                    st.subheader(metadata.get('title', item_id))
                    
                    # サムネイル表示
                    thumb_url = f"https://archive.org/services/img/{item_id}"
                    st.image(thumb_url, width=300)
                    
                    # メタデータ情報の抽出表示
                    st.write(f"**Identifier:** `{item_id}`")
                    st.write(f"**公開日:** {metadata.get('date', '不明')}")
                    
                    # 説明文（長すぎる場合は省略）
                    desc = metadata.get('description', '説明はありません。')
                    if isinstance(desc, list): desc = desc[0]
                    st.write(f"**概要:** {desc[:200]}...")
                    
                    # リンクボタン
                    st.link_button("Internet Archive で詳細を見る", f"https://archive.org/details/{item_id}")

else:
    st.info("検索キーワードを入力してエンターキーを押してください。")

# --- フッター ---
st.divider()
st.caption("Produced for degicon-aplink.com Project - 2026")