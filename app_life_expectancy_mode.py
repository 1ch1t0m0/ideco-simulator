
import streamlit as st

st.title("📊 iDeCo・NISA 老後資金シミュレーター（老後年数カスタマイズ対応）")

# 入力欄の折りたたみ表示
with st.expander("🔧 入力項目（クリックで表示/非表示）", expanded=False):
    年齢 = st.number_input("現在の年齢", value=50)
    受取開始年齢 = st.number_input("年金受取開始年齢", value=65)
    生存年齢 = st.number_input("何歳まで生きる想定ですか？", value=90)
    年金月額 = st.number_input("予想される年金月額（万円）", value=12.0)
    支出月額 = st.number_input("老後の月々支出額（万円）", value=18.0)
    iDeCo拠出額 = st.number_input("毎月のiDeCo拠出額（万円）", value=2.3)
    NISA元本 = st.number_input("今あるNISA用元本（万円）", value=200.0)
    想定利回り = st.number_input("想定利回り（％）", value=4.0)

老後期間 = 生存年齢 - 受取開始年齢
運用期間年数 = 受取開始年齢 - 年齢
年金総額 = 年金月額 * 12 * 老後期間
必要総額 = 支出月額 * 12 * 老後期間
不足額 = max(必要総額 - 年金総額, 0)

st.header("🧮 不足額 → 必要利回りのシミュレーション")

if 不足額 == 0:
    st.success("年金だけで老後資金をまかなえます！")
else:
    iDeCo元本 = iDeCo拠出額 * 12 * 運用期間年数

    if iDeCo元本 > 0:
        try:
            ideco_rate = ((不足額 / iDeCo元本) ** (1 / 運用期間年数) - 1) * 100
            st.subheader("① iDeCoのみで対応する場合")
            st.write(f"👉 必要利回り：**{ideco_rate:.2f}% / 年**")
        except:
            st.error("iDeCoのみ：計算エラー")
    else:
        st.info("iDeCo元本が0のためスキップ")

    if NISA元本 > 0:
        try:
            nisa_rate = ((不足額 / NISA元本) ** (1 / 運用期間年数) - 1) * 100
            st.subheader("② NISAのみで対応する場合")
            st.write(f"👉 必要利回り：**{nisa_rate:.2f}% / 年**")
        except:
            st.error("NISAのみ：計算エラー")
    else:
        st.info("NISA元本が0のためスキップ")

    合計元本 = iDeCo元本 + NISA元本
    if 合計元本 > 0:
        try:
            both_rate = ((不足額 / 合計元本) ** (1 / 運用期間年数) - 1) * 100
            st.subheader("③ iDeCo + NISA 併用の場合")
            st.write(f"👉 必要利回り：**{both_rate:.2f}% / 年**")
        except:
            st.error("併用：計算エラー")
    else:
        st.info("iDeCo・NISA元本が共に0のため計算できません")

st.header("🔁 利回りから必要資産額を逆算")

try:
    想定r = 想定利回り / 100
    iDeCo将来価値 = iDeCo拠出額 * 12 * ((1 + 想定r) ** 運用期間年数 - 1) / 想定r
    NISA将来価値 = NISA元本 * ((1 + 想定r) ** 運用期間年数)
    合計将来価値 = iDeCo将来価値 + NISA将来価値

    st.subheader("④ 想定利回りで資産を運用した場合の見込み資産額")
    st.write(f"📈 iDeCo： 約 **{iDeCo将来価値:.0f} 万円**")
    st.write(f"📈 NISA： 約 **{NISA将来価値:.0f} 万円**")
    st.write(f"📊 合計： 約 **{合計将来価値:.0f} 万円**")

    if 合計将来価値 >= 不足額:
        st.success("👍 想定利回りで老後資金をまかなえます！")
    else:
        st.warning(f"⚠️ 想定利回りでは不足分を補えません。あと約 **{不足額 - 合計将来価値:.0f} 万円** 足りません。")

except:
    st.error("将来価値の計算に失敗しました。")
