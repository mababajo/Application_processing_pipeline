# pipeline.py

from collections import deque  # Import deque for queue

# Step 1: Initialize
application_inbox = deque()   # Queue for incoming applications
processed_history = []        # Stack for processed applications

# Step 2: Ingest Data
messy_startups = [" TechCorp ", "bio-gen", "  AlphaHub  ", "Next-Gen "]

for startup in messy_startups:
    cleaned_name = startup.strip().lower()  # Remove spaces and lowercase
    application_inbox.append(cleaned_name)  # Add to queue

# Step 3: Process applications (FIFO)
while application_inbox:
    name = application_inbox.popleft()  # Remove from front of queue
    print(f"Approving: {name}")
    processed_history.append(name)       # Push onto stack

# Step 4: Undo last approval (LIFO)
if processed_history:
    last_processed = processed_history.pop()  # Remove last processed
    print(f"Reverting approval for: {last_processed}")