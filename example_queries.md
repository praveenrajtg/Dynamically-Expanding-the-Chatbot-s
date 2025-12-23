# Example Queries for Dynamic Knowledge Chatbot

## Sample Data Categories

### Technology & AI
- "What is artificial intelligence?"
- "How does machine learning work?"
- "Explain deep learning neural networks"
- "What are the benefits of cloud computing?"
- "How does blockchain technology work?"

### Science & Research
- "What is quantum computing?"
- "Explain climate change causes"
- "How do vaccines work?"
- "What is CRISPR gene editing?"
- "Describe renewable energy sources"

### Business & Finance
- "What is cryptocurrency?"
- "How does stock market trading work?"
- "Explain startup funding rounds"
- "What is digital marketing?"
- "How do supply chains work?"

### Health & Medicine
- "What are the symptoms of diabetes?"
- "How does the immune system work?"
- "What is telemedicine?"
- "Explain mental health awareness"
- "How do antibiotics work?"

## Test Queries by Complexity

### Simple Factual Queries
- "What is Python programming?"
- "Define machine learning"
- "What is a database?"
- "Explain API"
- "What is cybersecurity?"

### Complex Analytical Queries
- "Compare machine learning vs deep learning approaches"
- "What are the pros and cons of cloud vs on-premise solutions?"
- "How has AI evolved in the last decade?"
- "What are the ethical implications of artificial intelligence?"
- "Analyze the impact of remote work on productivity"

### Domain-Specific Queries
- "How to implement REST APIs in Python?"
- "What are best practices for database design?"
- "Explain microservices architecture patterns"
- "How to optimize machine learning models?"
- "What are DevOps deployment strategies?"

## Sample RSS Feeds to Add

### Technology News
- TechCrunch: `https://feeds.feedburner.com/TechCrunch`
- Ars Technica: `https://feeds.arstechnica.com/arstechnica/index`
- The Verge: `https://www.theverge.com/rss/index.xml`

### AI & Machine Learning
- AI News: `https://www.artificialintelligence-news.com/feed/`
- Machine Learning Mastery: `https://machinelearningmastery.com/feed/`

### Business & Startups
- Harvard Business Review: `https://feeds.hbr.org/harvardbusiness`
- Entrepreneur: `https://www.entrepreneur.com/latest.rss`

## Sample Web Pages to Monitor

### Documentation Sites
- Python Documentation: `https://docs.python.org/3/`
- AWS Documentation: `https://docs.aws.amazon.com/`
- React Documentation: `https://reactjs.org/docs/`

### Educational Resources
- Khan Academy: `https://www.khanacademy.org/`
- Coursera Blog: `https://blog.coursera.org/`
- edX Blog: `https://blog.edx.org/`

## Testing Scenarios

### 1. Basic Knowledge Retrieval
```
Query: "What is artificial intelligence?"
Expected: Should return relevant AI definitions and explanations
```

### 2. Source Attribution
```
Query: "Latest tech news"
Expected: Should show sources from RSS feeds with timestamps
```

### 3. Multi-Source Synthesis
```
Query: "How is AI being used in healthcare?"
Expected: Should combine information from multiple sources
```

### 4. Real-time Updates
```
Scenario: Add new RSS feed, wait for update, then query recent topics
Expected: Should include newly fetched content in responses
```

### 5. File Monitoring
```
Scenario: Add text file to monitored folder
Query: Content related to the new file
Expected: Should include file content in knowledge base
```

## Quick Start Test Commands

1. **Add Sample Data**: Click "🧪 Add Sample Data" button
2. **Test Basic Query**: "What is machine learning?"
3. **Add RSS Source**: Use TechCrunch feed URL
4. **Wait for Update**: Check sidebar for active status
5. **Query Recent News**: "What's happening in tech?"

## Advanced Testing

### Performance Testing
- Add 100+ documents and test query speed
- Monitor memory usage with large knowledge base
- Test concurrent source updates

### Accuracy Testing
- Compare responses with original source content
- Test relevance scoring with similar documents
- Verify source attribution accuracy

### Edge Cases
- Empty queries
- Very long queries (1000+ characters)
- Special characters and non-English text
- Duplicate content handling

## Monitoring Dashboard Features

### Real-time Stats
- Total documents count
- Active sources status
- Recent updates timeline
- Source distribution

### Interactive Elements
- Add/remove sources dynamically
- Refresh stats manually
- View source details
- Export chat history

## Sample Local Files Structure

Create these folders and files for testing:

```
./documents/
├── ai_basics.txt
├── programming_guide.txt
├── business_strategy.txt
└── research_papers/
    ├── ml_paper.txt
    └── ai_ethics.txt
```

Each file should contain relevant content for testing the file monitoring feature.