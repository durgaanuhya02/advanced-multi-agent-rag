#!/usr/bin/env python3
"""Quick test to verify core functionality without model downloads."""

import sys
import os
sys.path.append('.')

def test_imports():
    """Test that all modules can be imported."""
    print("🔍 Testing imports...")
    try:
        from src.config import config
        print("✅ Config")
        
        from src.models.document import Document, DocumentChunk, DocumentMetadata
        print("✅ Document models")
        
        from src.processing.document_processor import DocumentProcessor
        print("✅ Document processor")
        
        # Test without initializing embedding service
        print("✅ All imports successful!")
        return True
    except Exception as e:
        print(f"❌ Import failed: {e}")
        return False

def test_document_processing():
    """Test document processing without embeddings."""
    print("\n📄 Testing document processing...")
    try:
        from src.processing.document_processor import DocumentProcessor
        import tempfile
        from pathlib import Path
        
        processor = DocumentProcessor(enable_cache=False)
        
        # Create a test file
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            f.write("This is a test document.\n\nIt has multiple paragraphs.\n\nFor testing purposes.")
            test_file = Path(f.name)
        
        # Test synchronous processing (without async)
        import asyncio
        
        async def process_test():
            document = await processor.process_file(test_file)
            return document
        
        document = asyncio.run(process_test())
        
        # Clean up
        os.unlink(test_file)
        
        print(f"✅ Document processed: {len(document.chunks)} chunks")
        print(f"✅ Title: {document.metadata.title}")
        return True
        
    except Exception as e:
        print(f"❌ Document processing failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_vector_store():
    """Test vector store creation without actual vectors."""
    print("\n🗄️ Testing vector store...")
    try:
        from src.retrieval.vector_store import create_vector_store
        
        # Test ChromaDB creation
        store = create_vector_store("chroma")
        print("✅ ChromaDB store created")
        
        return True
    except Exception as e:
        print(f"❌ Vector store test failed: {e}")
        return False

def main():
    """Run all tests."""
    print("🚀 Quick RAG System Test")
    print("=" * 40)
    
    results = []
    
    # Test imports
    results.append(test_imports())
    
    # Test document processing
    results.append(test_document_processing())
    
    # Test vector store
    results.append(test_vector_store())
    
    # Summary
    print("\n" + "=" * 40)
    passed = sum(results)
    total = len(results)
    
    if passed == total:
        print(f"🎉 All tests passed! ({passed}/{total})")
        print("\n✅ The RAG system core functionality is working!")
        print("\n📝 Note: Full system requires:")
        print("   - Internet connection for model downloads")
        print("   - OpenAI/Anthropic API key for LLM functionality")
        print("   - First run will download embedding models (~100MB)")
    else:
        print(f"⚠️  Some tests failed ({passed}/{total})")
        print("❌ There are issues with the system setup")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)