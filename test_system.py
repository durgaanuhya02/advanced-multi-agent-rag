#!/usr/bin/env python3
"""Simple test script to verify the RAG system is working."""

import sys
import asyncio
from pathlib import Path

# Add current directory to path
sys.path.append('.')

from src.rag_orchestrator import rag_orchestrator

async def test_system():
    """Test the RAG system functionality."""
    print("🚀 Testing Advanced RAG System...")
    
    try:
        # Initialize system
        print("1. Initializing system...")
        await rag_orchestrator.initialize()
        print("✅ System initialized successfully!")
        
        # Check system stats
        print("\n2. Checking system statistics...")
        stats = await rag_orchestrator.get_system_stats()
        print(f"   📊 Documents: {stats['documents']}")
        print(f"   📄 Total Chunks: {stats['total_chunks']}")
        print(f"   🔧 Initialized: {stats['is_initialized']}")
        
        # Health check
        print("\n3. Performing health check...")
        health = await rag_orchestrator.health_check()
        print(f"   🏥 Health Status: {health['status']}")
        
        # Test query if documents are available
        if stats['documents'] > 0:
            print("\n4. Testing query functionality...")
            query = "What are the main applications of AI in healthcare?"
            print(f"   Query: {query}")
            
            response = await rag_orchestrator.query(query)
            print(f"   ✅ Answer: {response.answer[:200]}...")
            print(f"   📊 Confidence: {response.confidence_score:.2f}")
            print(f"   ⏱️  Processing Time: {response.processing_time:.2f}s")
            print(f"   📚 Sources: {len(response.sources)}")
        else:
            print("\n4. No documents available for testing queries")
        
        print("\n🎉 All tests completed successfully!")
        
    except Exception as e:
        print(f"❌ Error during testing: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_system())