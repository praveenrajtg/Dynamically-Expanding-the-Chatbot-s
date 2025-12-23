import streamlit as st
import json
from datetime import datetime, timedelta
import time
from knowledge_base import DynamicKnowledgeBase
from source_monitors import SourceMonitor, setup_file_monitor

# Page config
st.set_page_config(
    page_title="Dynamic Knowledge Bot",
    page_icon="🤖",
    layout="wide"
)

# Initialize session state
if 'kb' not in st.session_state:
    st.session_state.kb = DynamicKnowledgeBase()
    st.session_state.monitor = SourceMonitor(st.session_state.kb)
    st.session_state.kb.start_monitoring()
    
    # Auto-load sample documents on first run
    import os
    docs_folder = "./documents"
    if os.path.exists(docs_folder):
        for filename in os.listdir(docs_folder):
            if filename.endswith('.txt'):
                try:
                    with open(os.path.join(docs_folder, filename), 'r', encoding='utf-8') as f:
                        content = f.read()
                    st.session_state.kb.process_documents([{
                        'title': filename.replace('.txt', '').replace('_', ' ').title(),
                        'content': content
                    }], 'auto_loaded')
                except Exception as e:
                    pass

if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

# Sidebar - Source Management
st.sidebar.title("📊 Knowledge Sources")

# Add new source
with st.sidebar.expander("➕ Add New Source"):
    source_type = st.selectbox("Source Type", ["RSS Feed", "Web Pages", "Local Files"])
    source_id = st.text_input("Source ID", placeholder="e.g., tech_news")
    
    if source_type == "RSS Feed":
        rss_url = st.text_input("RSS URL", placeholder="https://example.com/feed.xml")
        update_interval = st.slider("Update Interval (minutes)", 5, 180, 60)
        
        if st.button("Add RSS Source"):
            if source_id and rss_url:
                st.session_state.monitor.setup_rss_monitor(source_id, rss_url, update_interval)
                st.success(f"RSS source '{source_id}' added!")
                st.rerun()
    
    elif source_type == "Web Pages":
        web_urls = st.text_area("URLs (one per line)", placeholder="https://example.com/page1\nhttps://example.com/page2")
        update_interval = st.slider("Update Interval (minutes)", 30, 360, 120)
        
        if st.button("Add Web Source"):
            if source_id and web_urls:
                urls = [url.strip() for url in web_urls.split('\n') if url.strip()]
                st.session_state.monitor.setup_web_monitor(source_id, urls, update_interval)
                st.success(f"Web source '{source_id}' added!")
                st.rerun()
    
    elif source_type == "Local Files":
        folder_path = st.text_input("Folder Path", placeholder="./documents")
        
        if st.button("Add File Source"):
            if source_id and folder_path:
                setup_file_monitor(st.session_state.kb, source_id, folder_path)
                st.success(f"File source '{source_id}' added!")
                st.rerun()

# Display active sources
st.sidebar.subheader("🔄 Active Sources")
for source_id, config in st.session_state.kb.sources.items():
    status_color = "🟢" if config['status'] == 'active' else "🔴" if 'error' in str(config['status']) else "🟡"
    st.sidebar.write(f"{status_color} **{source_id}** ({config['type']})")
    if config['last_updated']:
        last_update = datetime.fromisoformat(config['last_updated'])
        st.sidebar.caption(f"Updated: {last_update.strftime('%H:%M:%S')}")

# Main interface
col1, col2 = st.columns([2, 1])

with col1:
    st.title("🤖 Dynamic Knowledge Chatbot")
    
    # Chat interface
    chat_container = st.container()
    
    with chat_container:
        # Display chat history
        for i, message in enumerate(st.session_state.chat_history):
            if message['role'] == 'user':
                st.chat_message("user").write(message['content'])
            else:
                with st.chat_message("assistant"):
                    st.write(message['content'])
                    if 'sources' in message:
                        with st.expander("📚 Sources Used"):
                            for j, source in enumerate(message['sources']):
                                st.write(f"**Source {j+1}:** {source['metadata']['title']}")
                                st.caption(f"From: {source['metadata']['source']} | Relevance: {1-source['distance']:.2f}")
    
    # Chat input
    if prompt := st.chat_input("Ask me anything about the knowledge base..."):
        # Add user message
        st.session_state.chat_history.append({"role": "user", "content": prompt})
        
        # Query knowledge base
        results = st.session_state.kb.query(prompt, n_results=3)
        
        # Generate response
        if results:
            # Create a comprehensive response from multiple sources
            response_parts = []
            for i, result in enumerate(results):
                relevance = 1 - result['distance']
                if relevance > 0.1:  # Only include reasonably relevant results
                    content = result['content'][:300]  # Show more content
                    response_parts.append(f"**From {result['metadata']['title']}:**\n{content}")
            
            if response_parts:
                response = "\n\n".join(response_parts)
                if len(response_parts) > 1:
                    response += f"\n\n*Information compiled from {len(response_parts)} sources.*"
            else:
                response = "I found some related information but it may not be directly relevant to your question. Try rephrasing your query or adding more specific sources."
        else:
            response = "I don't have information about that topic yet. Click '🧪 Add Sample Data' or add sources in the sidebar to expand my knowledge base."
        
        # Add assistant message
        assistant_message = {"role": "assistant", "content": response}
        if results:
            assistant_message["sources"] = results
        
        st.session_state.chat_history.append(assistant_message)
        st.rerun()

with col2:
    st.subheader("📈 Knowledge Base Stats")
    
    # Real-time stats
    stats = st.session_state.kb.get_stats()
    
    # Metrics
    col_a, col_b = st.columns(2)
    with col_a:
        st.metric("Total Documents", stats['total_documents'])
    with col_b:
        st.metric("Active Sources", stats['sources'])
    
    # Source distribution
    if stats['source_distribution']:
        st.write("**Documents by Source:**")
        for source, count in stats['source_distribution'].items():
            st.write(f"• {source}: {count} docs")
    
    # Update history
    st.subheader("🕒 Recent Updates")
    if st.session_state.kb.update_history:
        recent_updates = st.session_state.kb.update_history[-5:]  # Last 5 updates
        for update in reversed(recent_updates):
            timestamp = datetime.fromisoformat(update['timestamp'])
            st.write(f"**{update['source']}** - {update['action']}")
            st.caption(f"{timestamp.strftime('%H:%M:%S')}")
    else:
        st.write("No updates yet")
    
    # Debug: Show available documents
    if st.checkbox("Show Debug Info"):
        st.write("**Available Documents:**")
        for i, doc in enumerate(st.session_state.kb.documents[:5]):  # Show first 5
            st.write(f"{i+1}. {doc['metadata']['title']}")
            st.caption(f"Content preview: {doc['content'][:100]}...")
    
    # Manual refresh button
    if st.button("🔄 Refresh Stats"):
        st.rerun()

# Footer
st.markdown("---")
st.markdown("💡 **Tip:** Add RSS feeds, web pages, or local files as sources to automatically expand the chatbot's knowledge!")

# Quick test data button
if st.button("🧪 Add Sample Data"):
    sample_docs = [
        {"title": "AI Basics", "content": "Artificial Intelligence is the simulation of human intelligence in machines."},
        {"title": "Machine Learning", "content": "Machine Learning is a subset of AI that enables computers to learn without explicit programming."},
        {"title": "Deep Learning", "content": "Deep Learning uses neural networks with multiple layers to model complex patterns."}
    ]
    st.session_state.kb.process_documents(sample_docs, "sample_data")
    st.success("Sample data added!")
    st.rerun()