# Dynamic Knowledge Chatbot 🤖

A self-updating chatbot system that automatically expands its knowledge base from multiple sources.

## Features

- **Real-time Knowledge Updates**: Automatically monitors RSS feeds, web pages, and local files
- **Vector Database**: Uses ChromaDB for efficient similarity search
- **Interactive Dashboard**: Live Streamlit interface with chat and monitoring
- **Multiple Source Types**: RSS feeds, web scraping, and file watching
- **Auto-refresh**: Periodic updates based on configurable intervals

## Quick Start

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**:
   ```bash
   streamlit run app.py
   ```
   Or double-click `run.bat` on Windows

3. **Access the Interface**:
   Open http://localhost:8501 in your browser

## Usage

### Adding Sources

1. **RSS Feeds**: Add news feeds, blogs, or any RSS source
2. **Web Pages**: Monitor specific web pages for updates  
3. **Local Files**: Watch folders for new .txt files

### Chatting

- Ask questions about any topic in your knowledge base
- View source attribution for each response
- See real-time stats and update history

### Monitoring

- Live dashboard shows document counts and source distribution
- Recent updates timeline
- Source status indicators (active/error/inactive)

## Example Sources

- Tech News: `https://feeds.feedburner.com/TechCrunch`
- Wikipedia: `https://en.wikipedia.org/wiki/Artificial_intelligence`
- Local docs: `./documents/` folder

## Architecture

- `knowledge_base.py`: Core vector database management
- `source_monitors.py`: Data source monitoring and updates
- `app.py`: Streamlit interface and chat functionality

The system runs background threads to monitor sources and automatically updates the vector database when new content is detected.