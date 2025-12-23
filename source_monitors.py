import feedparser
import requests
import os
import schedule
from datetime import datetime
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from typing import List, Dict, Any

class SourceMonitor:
    def __init__(self, knowledge_base):
        self.kb = knowledge_base
        
    def setup_rss_monitor(self, source_id: str, url: str, update_interval: int = 60):
        """Monitor RSS feed for updates"""
        def update_rss():
            try:
                feed = feedparser.parse(url)
                documents = []
                
                for entry in feed.entries[:10]:  # Limit to recent 10 entries
                    documents.append({
                        'title': entry.get('title', ''),
                        'content': entry.get('summary', entry.get('description', ''))
                    })
                
                self.kb.process_documents(documents, source_id)
                self.kb.sources[source_id]['status'] = 'active'
                self.kb.sources[source_id]['last_updated'] = datetime.now().isoformat()
                
            except Exception as e:
                self.kb.sources[source_id]['status'] = f'error: {str(e)}'
        
        schedule.every(update_interval).minutes.do(update_rss)
        self.kb.add_source(source_id, {
            'type': 'rss',
            'url': url,
            'update_interval': update_interval
        })
    
    def setup_web_monitor(self, source_id: str, urls: List[str], update_interval: int = 120):
        """Monitor web pages for updates"""
        def update_web():
            try:
                documents = []
                for url in urls:
                    response = requests.get(url, timeout=10)
                    if response.status_code == 200:
                        # Simple text extraction (in production, use proper HTML parsing)
                        content = response.text[:2000]  # Limit content
                        documents.append({
                            'title': url.split('/')[-1],
                            'content': content
                        })
                
                self.kb.process_documents(documents, source_id)
                self.kb.sources[source_id]['status'] = 'active'
                self.kb.sources[source_id]['last_updated'] = datetime.now().isoformat()
                
            except Exception as e:
                self.kb.sources[source_id]['status'] = f'error: {str(e)}'
        
        schedule.every(update_interval).minutes.do(update_web)
        self.kb.add_source(source_id, {
            'type': 'web',
            'urls': urls,
            'update_interval': update_interval
        })

class FileWatcher(FileSystemEventHandler):
    def __init__(self, knowledge_base, source_id):
        self.kb = knowledge_base
        self.source_id = source_id
        
    def on_modified(self, event):
        if not event.is_directory and event.src_path.endswith('.txt'):
            try:
                with open(event.src_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                documents = [{
                    'title': os.path.basename(event.src_path),
                    'content': content
                }]
                
                self.kb.process_documents(documents, self.source_id)
                self.kb.sources[self.source_id]['status'] = 'active'
                self.kb.sources[self.source_id]['last_updated'] = datetime.now().isoformat()
                
            except Exception as e:
                self.kb.sources[self.source_id]['status'] = f'error: {str(e)}'

def setup_file_monitor(knowledge_base, source_id: str, folder_path: str):
    """Monitor local folder for file changes"""
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
    
    event_handler = FileWatcher(knowledge_base, source_id)
    observer = Observer()
    observer.schedule(event_handler, folder_path, recursive=True)
    observer.start()
    
    knowledge_base.add_source(source_id, {
        'type': 'file',
        'folder_path': folder_path,
        'observer': observer
    })
    
    return observer