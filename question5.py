import time

print("--- Question 5: Stop-and-Wait ARQ Simulation ---")
print("Name: Swasthik Yesh ")
print("USN: 4MW23CS171\n")
print("Simulation starting... (Frame 3 will be lost, ACK for Frame 4 will be lost)\n")

current_frame_num = 1
total_frames = 5

while current_frame_num <= total_frames:
    
    print(f"SENDER:   Sending Frame {current_frame_num}...")
    time.sleep(1)

    if current_frame_num == 3:
        print(f"*** (Frame {current_frame_num} is LOST on the way to receiver) ***")
        print("SENDER:   (Timer times out)...")
        print(f"SENDER:   RE-SENDING Frame {current_frame_num}...")
        time.sleep(1)
        
    print(f"RECEIVER: Received Frame {current_frame_num}.")
    
    ack_num = current_frame_num + 1
    print(f"RECEIVER: Sending ACK {ack_num}...")
    time.sleep(1)
    
    if current_frame_num == 4:
        print(f"*** (ACK {ack_num} is LOST on the way to sender) ***")
        print("SENDER:   (Timer times out)...")
        print(f"SENDER:   RE-SENDING Frame {current_frame_num} (Frame 4)...")
        time.sleep(1)
        
        print(f"RECEIVER: Received duplicate Frame {current_frame_num}. Discarding.")
        print(f"RECEIVER: RE-SENDING ACK {ack_num}...")
        time.sleep(1)
    
    print(f"SENDER:   Received ACK {ack_num}. Ready for next frame.")
    print("-" * 30)
    
    current_frame_num += 1

print("\nSimulation complete. All 5 frames have been successfully ACK'd.")