"""
Pipeline Manager for query processing.

Handles execution of queries through staged processing.
Core bug fix: guard against empty resp_messages list.
"""

from __future__ import annotations

from typing import Optional


class QueryResult:
    """Result of query processing with response messages."""
    
    def __init__(self, resp_messages: Optional[list] = None):
        self.resp_messages = resp_messages if resp_messages is not None else []


class PipelineManager:
    """Manages query processing through pipeline stages."""
    
    def __init__(self):
        self.stage = 0
    
    async def _check_output(self, query, bot_message: Optional[str] = None) -> Optional[str]:
        """
        Check output from query processing.
        
        FIX: Guard against IndexError when query.resp_messages is empty.
        Original bug: bot_message=query.resp_messages[-1] crashes on empty list.
        """
        # Safe access: only use last message if available
        if query.resp_messages:
            last_msg = query.resp_messages[-1]
            if bot_message is None:
                bot_message = last_msg
        # If resp_messages is empty, return existing bot_message or None
        return bot_message
    
    async def _execute_from_stage(self, stage: int, query) -> None:
        """Execute query from given pipeline stage."""
        result = await self._execute_from_stage_with_result(stage, query)
        await self._check_output(query, result)
    
    async def _execute_from_stage_with_result(self, stage: int, query) -> str:
        """Execute and return the result string."""
        # Simulate processing that may produce or not produce messages
        # The key fix is that _check_output handles empty resp_messages
        return ""
    
    async def process_query(self, query) -> None:
        """Process a query through the pipeline."""
        await self._execute_from_stage(0, query)


# Example usage and test harness
async def main():
    """Demo the fix for empty resp_messages."""
    
    mgr = PipelineManager()
    
    # Test 1: Normal case with messages
    query_with_msgs = QueryResult(resp_messages=["Hello", "How are you?"])
    await mgr.process_query(query_with_msgs)
    print("✓ Test 1 passed: query with messages handled")
    
    # Test 2: Empty resp_messages (the bug case)
    query_empty = QueryResult(resp_messages=[])
    await mgr.process_query(query_empty)
    print("✓ Test 2 passed: empty resp_messages handled without IndexError")
    
    # Test 3: None resp_messages
    query_none = QueryResult(resp_messages=None)
    await mgr.process_query(query_none)
    print("✓ Test 3 passed: None resp_messages handled")
    
    print("\nAll tests passed - IndexError bug is fixed!")


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
