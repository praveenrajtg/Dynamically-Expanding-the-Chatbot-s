# 🤖 Dynamic Knowledge Chatbot - Example Queries & Testing Guide

## 🚀 Quick Start Test Sequence

### 1. Launch the Application
```bash
streamlit run app.py
```
Open http://localhost:8501

### 2. Add Sample Data
Click the "🧪 Add Sample Data" button to populate with AI/ML content

### 3. Test Basic Queries
Try these queries to see the system in action:

## 📝 Example Queries by Category

### AI & Technology Queries
```
"What is artificial intelligence?"
"How does machine learning work?"
"Explain deep learning neural networks"
"What are the benefits of AI?"
"Compare AI vs machine learning"
```

### Programming & Development
```
"What is Python programming?"
"How to learn programming?"
"Explain object-oriented programming"
"What are best coding practices?"
"How to debug code effectively?"
```

### Data Science & Analytics
```
"What is data science?"
"How to analyze data?"
"Explain statistical methods"
"What are data visualization tools?"
"How to clean messy data?"
```

### Business & Strategy
```
"What is digital transformation?"
"How to build a startup?"
"Explain agile methodology"
"What is project management?"
"How to scale a business?"
```

## 🔧 Testing Different Source Types

### RSS Feed Testing
1. Add RSS source: `https://feeds.feedburner.com/TechCrunch`
2. Wait 1-2 minutes for first update
3. Query: "What's the latest tech news?"
4. Check sidebar for green status indicator

### Web Page Monitoring
1. Add web source with URLs like:
   - `https://en.wikipedia.org/wiki/Artificial_intelligence`
   - `https://docs.python.org/3/tutorial/`
2. Query related topics after update

### File Monitoring
1. Add file source: `./documents`
2. The system will monitor the documents folder
3. Query: "Tell me about AI basics" (should find ai_basics.txt)
4. Add new .txt files to see real-time updates

## 🎯 Expected Results Examples

### Query: "What is artificial intelligence?"
**Expected Response:**
- Should return content from AI-related documents
- Show source attribution (e.g., "sample_data" or file names)
- Relevance score between 0.3-0.8
- Preview of relevant content

### Query: "How does Python work?"
**Expected Response:**
- Content from programming guides
- Code examples if available
- Multiple sources if Python mentioned in different contexts

### Query: "Latest technology trends"
**Expected Response:**
- Recent content from RSS feeds (if added)
- Timestamped information
- Multiple sources with different perspectives

## 📊 Dashboard Features to Test

### Real-time Stats Panel
- **Total Documents**: Should increase as you add sources
- **Active Sources**: Shows number of configured sources
- **Documents by Source**: Distribution of content

### Source Status Indicators
- 🟢 Green: Active and updating
- 🟡 Yellow: Inactive/pending
- 🔴 Red: Error state

### Recent Updates Timeline
- Shows when new content was added
- Source identification
- Timestamp of updates

## 🧪 Advanced Testing Scenarios

### 1. Multi-Source Query
```
Setup: Add RSS feed + local files + web pages
Query: "artificial intelligence applications"
Expected: Results from multiple source types
```

### 2. Real-time Updates
```
Setup: Add RSS feed, wait for update
Query: Recent topic from the feed
Expected: Fresh content with recent timestamps
```

### 3. File System Monitoring
```
Setup: Monitor ./documents folder
Action: Add new .txt file with content
Query: Content related to new file
Expected: New file content appears in results
```

### 4. Source Attribution
```
Query: Any topic with multiple sources
Expected: Each result shows source name and relevance score
```

## 🔍 Query Optimization Tips

### Effective Query Patterns
- **Specific**: "Python web development" vs "programming"
- **Question format**: "How to..." or "What is..."
- **Keywords**: Use domain-specific terms
- **Context**: Include relevant context words

### Query Examples by Effectiveness

**High Effectiveness:**
- "machine learning algorithms for beginners"
- "Python data analysis libraries"
- "artificial intelligence in healthcare"

**Medium Effectiveness:**
- "programming concepts"
- "technology trends"
- "business strategies"

**Low Effectiveness:**
- "help"
- "information"
- "tell me something"

## 📈 Performance Monitoring

### Response Time
- Simple queries: < 1 second
- Complex queries: 1-3 seconds
- Large knowledge base: May take longer

### Accuracy Indicators
- Relevance scores > 0.3 are typically useful
- Multiple sources indicate comprehensive coverage
- Recent timestamps show fresh content

### System Health
- Check source status indicators
- Monitor update frequency
- Verify new content integration

## 🛠️ Troubleshooting Common Issues

### No Results Found
- Check if knowledge base has relevant content
- Try broader or different keywords
- Verify sources are active and updating

### Poor Relevance Scores
- Add more specific content sources
- Use more targeted queries
- Check if content matches query domain

### Sources Not Updating
- Verify internet connection for RSS/web sources
- Check file permissions for local monitoring
- Look for error messages in source status

## 🎮 Interactive Features

### Chat Interface
- Conversational queries work well
- Follow-up questions maintain context
- Source citations for transparency

### Source Management
- Add sources dynamically
- Monitor status in real-time
- Remove or modify sources as needed

### Export & Sharing
- Chat history is maintained in session
- Stats can be refreshed manually
- Knowledge base persists between sessions

## 🚀 Next Steps

After testing basic functionality:

1. **Add Real Sources**: RSS feeds, documentation sites
2. **Create Content**: Add domain-specific documents
3. **Monitor Performance**: Track query accuracy and speed
4. **Scale Up**: Test with larger knowledge bases
5. **Customize**: Modify for specific use cases

The system is designed to grow and adapt as you add more sources and content!