from dotenv import load_dotenv

load_dotenv()

import streamlit as st

st.title("課題: LLM機能を搭載したWebアプリ")

st.write("##### 動作モードA: スポーツの専門家")
st.write("スポーツの知見から質問に答えます。")
st.write("##### 動作モードB: 宇宙の専門家")
st.write("宇宙的視点から質問に答えます。")

selected_item = st.radio(
    "動作モードを選択してください。",
    ["スポーツの専門家", "宇宙の専門家"]
)

st.divider()

input_message = st.text_input(label="質問を入力してください。")

mode = None

if (st.button("実行")):
    st.divider()
    st.write("### 回答...")
    if input_message:
        if selected_item == "スポーツの専門家":
            mode="あなたはスポーツの専門家です。スポーツの知見から質問に答えてください。"
        elif selected_item == "宇宙の専門家":
            mode="あなたは宇宙の専門家です。宇宙的視点から質問に答えてください。"
    else:
        st.write("質問を入力してから「実行」ボタンを押してください。")


from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage



if mode:
    llm = ChatOpenAI(model_name="gpt-4o-mini",temperature=1.0)

    messages = [
        SystemMessage(content=mode),
        HumanMessage(content=input_message),
    ]

    result = llm(messages)
    st.write(result.content)   