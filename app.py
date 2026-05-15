import streamlit as st
from internetarchive import search_items, get_item

# --- ページ設定 ---
st.set_page_config(page_title="昭和歌謡 SP盤 Explorer", page_icon="🎙️", layout="wide")

# --- サイドバー：検索条件 ---
st.sidebar.title("🎙️ SP盤 検索設定")
# SP盤音源を狙うため、取得件数を調整
max_results = st.sidebar.slider("取得件数", 5, 40, 15)

# --- メインエリア ---
st.title("🎙️ 昭和歌謡 SP盤 デジタルアーカイブ")
st.markdown("1920年代〜50年代のSP盤（78rpm）音源を Internet Archive から抽出します。")

# 検索入力
query = st.text_input("歌手名、曲名、または時代キーワードを入力（例: 藤山一郎, 渡辺はま子, 歌謡曲）", "")

if query:
    with st.spinner("アーカイブからSP盤を探しています..."):
        # 【ポイント】 collection:78rpm を指定してSP盤プロジェクトに限定します
        search_query = f"{query} AND collection:78rpm"
        
        search_results = search_items(search_query)
        
        results = []
        for i, result in enumerate(search_results):
            if i >= max_results:
                break
            results.append(result)

        if not results:
            st.warning("該当する音源が見つかりませんでした。別のキーワード（英語名など）を試してください。")
        else:
            # 2列構成で表示
            cols = st.columns(2)
            for i, result in enumerate(results):
                item_id = result['identifier']
                try:
                    item = get_item(item_id)
                    metadata = item.metadata
                    
                    with cols[i % 2]:
                        with st.container(border=True):
                            st.subheader(metadata.get('title', item_id))
                            
                            # レコードのラベル画像を表示
                            st.image(f"https://archive.org/services/img/{item_id}", width=250, caption="Record Label")
                            
                            # アーティスト情報
                            creator = metadata.get('creator', '不明')
                            st.write(f"**歌手/演奏:** {creator}")
                            st.write(f"**公開/録音年:** {metadata.get('date', '不明')}")
                            
                            # 音声プレイヤーの埋め込み（直接再生可能にする）
                            embed_url = f"https://archive.org/embed/{item_id}&playlist=1"
                            st.components.v1.iframe(embed_url, height=120)
                            
                            # 詳細リンク
                            st.link_button("Internet Archive で詳細を見る", f"https://archive.org/details/{item_id}")
                except:
                    continue
else:
    st.info("戦前・戦後の懐かしい歌手名などを入力して検索してください。")

st.divider()
st.caption("Produced for degicon-aplink.com Project - 2026 / Specializing in 78rpm Collection")
