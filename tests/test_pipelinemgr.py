"""
Tests for pipelinemgr.py - IndexError bug fix.

Verifies that resp_messages access is guarded against empty lists.
"""

import asyncio
from src.pipeline.pipelinemgr import PipelineManager, QueryResult


async def test_empty_resp_messages():
    """Test that empty resp_messages does not cause IndexError."""
    mgr = PipelineManager()
    query = QueryResult(resp_messages=[])
    
    # This should NOT raise IndexError
    result = await mgr._check_output(query, bot_message=None)
    assert result is None, f"Expected None, got {result!r}"
    print("  PASS: empty resp_messages returns None")


async def test_normal_resp_messages():
    """Test that normal resp_messages still works correctly."""
    mgr = PipelineManager()
    query = QueryResult(resp_messages=["Hello world", "How are you?"])
    
    result = await mgr._check_output(query, bot_message=None)
    assert result == "How are you?", f"Expected 'How are you?', got {result!r}"
    print("  PASS: normal resp_messages returns last message")


async def test_none_resp_messages():
    """Test that None resp_messages is handled."""
    mgr = PipelineManager()
    query = QueryResult(resp_messages=None)
    
    result = await mgr._check_output(query, bot_message=None)
    assert result is None, f"Expected None, got {result!r}"
    print("  PASS: None resp_messages returns None")


async def test_single_message():
    """Test that single message in resp_messages works."""
    mgr = PipelineManager()
    query = QueryResult(resp_messages=["Only message"])
    
    result = await mgr._check_output(query, bot_message=None)
    assert result == "Only message", f"Expected 'Only message', got {result!r}"
    print("  PASS: single message returns that message")


async def main():
    """Run all tests."""
    print("Running pipelinemgr tests...\n")
    await test_empty_resp_messages()
    await test_normal_resp_messages()
    await test_none_resp_messages()
    await test_single_message()
    print("\n✓ All tests passed!")


if __name__ == "__main__":
    asyncio.run(main())
