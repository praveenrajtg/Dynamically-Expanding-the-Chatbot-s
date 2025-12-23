"""
Quick Test Script for Dynamic Knowledge Chatbot
Run this to test the system functionality
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from knowledge_base import DynamicKnowledgeBase
from source_monitors import SourceMonitor

def test_basic_functionality():
    print("Testing Dynamic Knowledge Base System")
    print("=" * 50)
    
    # Initialize system
    kb = DynamicKnowledgeBase()
    monitor = SourceMonitor(kb)
    
    # Add sample data
    sample_docs = [
        {
            "title": "AI Overview",
            "content": "Artificial Intelligence is transforming industries through automation and intelligent decision-making."
        },
        {
            "title": "Python Basics",
            "content": "Python is a versatile programming language popular for web development, data science, and AI applications."
        },
        {
            "title": "Machine Learning",
            "content": "Machine Learning enables computers to learn patterns from data without explicit programming."
        },
        {
            "title": "Cloud Computing",
            "content": "Cloud computing provides on-demand access to computing resources over the internet."
        }
    ]
    
    print("Adding sample documents...")
    kb.process_documents(sample_docs, "test_source")
    
    # Test queries
    test_queries = [
        "What is artificial intelligence?",
        "How does Python work?",
        "Explain machine learning",
        "What are cloud services?",
        "Tell me about programming"
    ]
    
    print(f"\nKnowledge Base Stats:")
    stats = kb.get_stats()
    print(f"   Total Documents: {stats['total_documents']}")
    print(f"   Sources: {stats['sources']}")
    
    print(f"\nTesting Queries:")
    print("-" * 30)
    
    for query in test_queries:
        print(f"\nQuery: '{query}'")
        results = kb.query(query, n_results=2)
        
        if results:
            print(f"Found {len(results)} relevant results:")
            for i, result in enumerate(results, 1):
                relevance = 1 - result['distance']
                print(f"  {i}. {result['metadata']['title']} (Relevance: {relevance:.2f})")
                print(f"     Preview: {result['content'][:100]}...")
        else:
            print("  No relevant results found")
    
    print(f"\nTest completed successfully!")
    print(f"Now run 'streamlit run app.py' to use the interactive interface")

if __name__ == "__main__":
    test_basic_functionality()