import time
import asyncio
# --- Synchronous Example ---
def sync_delay(task_id, delay_sec):
    """A synchronous function that blocks execution using time.sleep()."""
    print(f"SYNC Task {task_id}: Starting delay of {delay_sec}s...")
    # time.sleep() BLOCKS the entire program, forcing sequential execution
    time.sleep(delay_sec) 
    print(f"SYNC Task {task_id}: Finished delay.")
def run_sync_tasks():
    start_time = time.perf_counter()
    print("--- Starting Synchronous Tasks ---")
    # Task 1 must finish before Task 2 can start.
    sync_delay(1, 2)
    sync_delay(2, 2)
    end_time = time.perf_counter()
    print(f"--- Synchronous Execution Time: {end_time - start_time:.2f} seconds ---\n")
# --- Asynchronous Example---
async def async_delay(task_id, delay_sec):
    """An asynchronous function that yields control using asyncio.sleep()."""
    print(f"ASYNC Task {task_id}: Starting delay of {delay_sec}s...")
    # await asyncio.sleep() YIELDS control, allowing other tasks to run.
    await asyncio.sleep(delay_sec) 
    print(f"ASYNC Task {task_id}: Finished delay.")
async def run_async_tasks():
    start_time = time.perf_counter()
    print("--- Starting Asynchronous Tasks (Concurrent) ---")
    # Create two tasks
    task1 = async_delay(1, 2)
    task2 = async_delay(2, 2)
    # Run tasks concurrently. Total time is the time of the longest task.
    await asyncio.gather(task1, task2)
    end_time = time.perf_counter()
    print(f"--- Asynchronous Execution Time: {end_time - start_time:.2f} seconds ---")
# --- Main execution block ---
if __name__ == "__main__":
    # Measure Sync Execution
    run_sync_tasks()
    # Measure Async Execution
    asyncio.run(run_async_tasks())