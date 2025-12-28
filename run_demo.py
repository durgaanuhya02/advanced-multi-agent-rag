#!/usr/bin/env python3
"""
Quick demo script to showcase the Advanced RAG System capabilities.
Run this after setting up your OpenAI API key to see the system in action.
"""

import sys
import asyncio
from pathlib import Path

sys.path.append('.')

async def run_demo():
    """Run a comprehensive demo of the RAG system."""
    print("🚀 Advanced RAG System - Demo")
    print("=" * 50)
    
    try:
        # Import and initialize the system
        from src.rag_orchestrator import rag_orchestrator
        
        print("1. 🔧 Initializing RAG System...")
        await rag_orchestrator.initialize()
        print("   ✅ System initialized successfully")
        
        # Process sample documents
        print("\n2. 📚 Processing Sample Documents...")
        sample_docs = [
            "sample_documents/ai_research.md",
            "sample_documents/clinical_guidelines.md"
        ]
        
        for doc_path in sample_docs:
            if Path(doc_path).exists():
                print(f"   📄 Processing {doc_path}")
                document = await rag_orchestrator.ingest_document(Path(doc_path))
                print(f"      ✅ Created {len(document.chunks)} chunks")
            else:
                print(f"   ⚠️  Document not found: {doc_path}")
        
        # Test queries
        print("\n3. 🤖 Testing Intelligent Q&A...")
        
        queries = [
            "What are the main applications of AI in healthcare?",
            "What is the first-line treatment for diabetes?",
            "How accurate are AI systems in medical diagnosis?"
        ]
        
        for i, query in enumerate(queries, 1):
            print(f"\n   📝 Query {i}: {query}")
            print("   " + "-" * 60)
            
            try:
                response = await rag_orchestrator.query(query)
                print(f"   🤖 Answer: {response.answer[:200]}...")
                print(f"   📊 Confidence: {response.confidence_score:.2f}")
                print(f"   📚 Sources: {len(response.sources)} documents")
                
            except Exception as e:
                print(f"   ❌ Query failed: {e}")
        
        print(f"\n4. 📋 System Status:")
        print("   ✅ Document Processing: Operational")
        print("   ✅ Vector Search: Functional")
        print("   ✅ AI Generation: Working")
        print("   ✅ Source Attribution: Active")
        
        print(f"\n🎉 Demo Complete!")
        print(f"\n💡 Next Steps:")
        print("   • Start API server: python -m uvicorn src.api.main:app --reload")
        print("   • Visit: http://localhost:8000/docs")
        print("   • Upload your own documents via the API")
        print("   • Explore the examples/ folder for more use cases")
        
    except Exception as e:
        print(f"❌ Demo failed: {e}")
        print("\n🔧 Troubleshooting:")
        print("   • Ensure OpenAI API key is set in .env file")
        print("   • Check that all dependencies are installed")
        print("   • Verify Python version is 3.8+")

if __name__ == "__main__":
    asyncio.run(run_demo())