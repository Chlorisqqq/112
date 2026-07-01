import streamlit as st
import pandas as pd
from datetime import datetime
from config import Config
from models import MarketActivity
from data_store import DataStore
from scraper import Scraper
from ai_summarizer import AISummarizer

st.set_page_config(
    page_title="Market Scan - 市场扫描工具",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Market Scan - 市场扫描工具")
st.markdown("---")

if 'data_store' not in st.session_state:
    st.session_state.data_store = DataStore()

if 'scraper' not in st.session_state:
    st.session_state.scraper = Scraper()

if 'ai_summarizer' not in st.session_state:
    st.session_state.ai_summarizer = AISummarizer()

tab1, tab2, tab3, tab4 = st.tabs(["📋 数据管理", "🔍 数据采集", "🤖 AI总结", "📤 数据导出"])

with tab1:
    st.header("数据管理")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        df = st.session_state.data_store.get_dataframe()
        if not df.empty:
            st.dataframe(df, use_container_width=True)
        else:
            st.info("暂无数据，请先采集数据或导入数据。")
    
    with col2:
        st.subheader("操作")
        
        if st.button("📝 添加手动记录"):
            st.session_state.show_add_form = True
        
        if st.button("🗑️ 清空所有数据", type="primary"):
            st.session_state.confirm_clear = True

        if st.session_state.get("confirm_clear"):
            st.warning("确认要清空所有数据吗？")
            confirm_col, cancel_col = st.columns(2)
            with confirm_col:
                if st.button("确认清空", key="confirm_clear_yes"):
                    st.session_state.data_store.clear_data()
                    st.session_state.confirm_clear = False
                    st.success("数据已清空！")
                    st.rerun()
            with cancel_col:
                if st.button("取消", key="confirm_clear_no"):
                    st.session_state.confirm_clear = False
                    st.rerun()
        
        if df.empty:
            if st.button("🎯 加载演示数据"):
                demo_activities = st.session_state.scraper.create_demo_data()
                for activity in demo_activities:
                    st.session_state.ai_summarizer.process_activity(activity)
                st.session_state.data_store.add_activities(demo_activities)
                st.success(f"已加载 {len(demo_activities)} 条演示数据！")
                st.rerun()
    
    if 'show_add_form' in st.session_state and st.session_state.show_add_form:
        st.subheader("添加新记录")
        with st.form("add_activity_form"):
            col1, col2 = st.columns(2)
            with col1:
                country = st.selectbox("国家", Config.COUNTRIES)
                brand = st.selectbox("品牌", Config.BRANDS)
                title = st.text_input("标题")
            with col2:
                link = st.text_input("链接")
                date = st.date_input("日期", min_value=datetime(2026, 2, 1), max_value=datetime(2026, 6, 30))
                classification = st.selectbox("内容分类", Config.CONTENT_CLASSIFICATIONS)
            
            content = st.text_area("内容")
            summary_zh = st.text_area("中文摘要（可选）")
            
            submitted = st.form_submit_button("添加记录")
            if submitted:
                activity = MarketActivity(
                    country=country,
                    brand=brand,
                    title=title,
                    content=content or title,
                    summary_zh=summary_zh,
                    classification=classification,
                    link=link,
                    date=datetime.combine(date, datetime.min.time())
                )
                st.session_state.data_store.add_activity(activity)
                st.success("记录已添加！")
                st.session_state.show_add_form = False
                st.rerun()

with tab2:
    st.header("数据采集")
    
    st.subheader("配置")
    col1, col2 = st.columns(2)
    with col1:
        selected_countries = st.multiselect("选择国家", Config.COUNTRIES, default=Config.COUNTRIES)
    with col2:
        selected_brands = st.multiselect("选择品牌", Config.BRANDS, default=Config.BRANDS)
    
    st.subheader("日期范围")
    col1, col2 = st.columns(2)
    with col1:
        start_month = st.selectbox("开始月份", [2, 3, 4, 5, 6], index=0)
    with col2:
        end_month = st.selectbox("结束月份", [2, 3, 4, 5, 6], index=4)
    
    if st.button("🚀 开始采集", type="primary"):
        with st.spinner("正在采集数据..."):
            activities = st.session_state.scraper.create_demo_data()
            st.session_state.data_store.add_activities(activities)
            st.success(f"成功采集 {len(activities)} 条数据！")
            st.rerun()

with tab3:
    st.header("AI内容总结")
    
    st.subheader("AI配置")
    api_key = st.text_input("OpenAI API Key", type="password", value=Config.OPENAI_API_KEY)
    base_url = st.text_input("API Base URL", value=Config.OPENAI_BASE_URL)
    
    df = st.session_state.data_store.get_dataframe()
    
    if not df.empty:
        st.subheader("待处理数据")
        
        need_summary = df[df['内容小结（中文）'] == '']
        st.write(f"需要总结的记录数: {len(need_summary)}")
        
        if len(need_summary) > 0:
            if st.button("🤖 使用AI总结所有未总结内容", type="primary"):
                with st.spinner("正在使用AI进行总结..."):
                    activities = st.session_state.data_store.get_all_activities()
                    for i, activity in enumerate(activities):
                        if not activity.summary_zh:
                            st.session_state.ai_summarizer.process_activity(activity)
                            st.session_state.data_store.update_activity(i, activity)
                    st.success("AI总结完成！")
                    st.rerun()
        
        st.subheader("单条记录处理")
        if len(df) > 0:
            selected_index = st.selectbox("选择记录", range(len(df)), format_func=lambda x: df.iloc[x]['Title/Content_文章标题'][:50] + '...')
            if st.button("✨ 总结选中记录"):
                activities = st.session_state.data_store.get_all_activities()
                if selected_index < len(activities):
                    activity = activities[selected_index]
                    st.session_state.ai_summarizer.process_activity(activity)
                    st.session_state.data_store.update_activity(selected_index, activity)
                    st.success("总结完成！")
                    st.rerun()

with tab4:
    st.header("数据导出")
    
    df = st.session_state.data_store.get_dataframe()
    
    if not df.empty:
        st.subheader("导出格式")
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("📥 导出为 Excel"):
                filepath = st.session_state.data_store.export_to_excel()
                with open(filepath, 'rb') as f:
                    st.download_button(
                        label="下载 Excel 文件",
                        data=f,
                        file_name=filepath.split('\\')[-1],
                        mime='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
                    )
        
        with col2:
            if st.button("📥 导出为 CSV"):
                filepath = st.session_state.data_store.export_to_csv()
                with open(filepath, 'rb') as f:
                    st.download_button(
                        label="下载 CSV 文件",
                        data=f,
                        file_name=filepath.split('\\')[-1],
                        mime='text/csv'
                    )
        
        st.subheader("数据预览")
        st.dataframe(df, use_container_width=True)
    else:
        st.info("暂无数据可导出。")

st.markdown("---")
st.caption("Market Scan Tool | 2026")
