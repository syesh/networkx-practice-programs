import time
import os

print("\n--- Question 6: Sliding Window Protocol (Text Animation) ---")
print("Name: Swasthik Yesh")
print("USN: 4MW23CS171\n")
WINDOW_SIZE = 4
TOTAL_FRAMES = 10

frames_to_send = list(range(1, TOTAL_FRAMES + 1))
window_start = 0
ack_received = 0

print(f"Configuration: Window Size = {WINDOW_SIZE}, Total Frames = {TOTAL_FRAMES}\n")

def print_window_state(start, size, total):
    window = list(range(start + 1, min(start + size + 1, total + 1)))
    print(f"  Window state: [Frames {window}]")

while ack_received < TOTAL_FRAMES:
    print(f"--- Event: ACK {ack_received} received. Window slides. ---")
    
    print_window_state(window_start, WINDOW_SIZE, TOTAL_FRAMES)
    
    frames_in_window = list(range(window_start + 1, min(window_start + 1 + WINDOW_SIZE, TOTAL_FRAMES + 1)))
    print(f"SENDER:   Sending frames: {frames_in_window}")
    
    if not frames_in_window:
        print("All frames sent and acknowledged.")
        break
        
    oldest_frame_sent = frames_in_window[0]
    
    print(f"RECEIVER: Received Frame {oldest_frame_sent}.")
    
    ack_to_send = oldest_frame_sent + 1
    print(f"RECEIVER: Sending ACK {ack_to_send}...")
    
    print(f"SENDER:   Received ACK {ack_to_send}.")
    
    ack_received = oldest_frame_sent
    window_start = ack_received

print("\nSimulation complete.")