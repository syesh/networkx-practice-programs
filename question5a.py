
import matplotlib.pyplot as plt

print("--- Question 5: Stop-and-Wait Diagram Generator ---")
print("Name: Swasthik Yesh")
print("Generating diagram... A new window will pop up.")


fig, ax = plt.subplots(figsize=(10, 12))
ax.set_title("Stop-and-Wait ARQ: Frame 3 Lost, ACK 4 Lost", fontsize=14)
ax.set_ylim(16, 0)
ax.set_xlim(0, 12)
ax.set_xlabel("Participants")
ax.set_ylabel("Time ->")

ax.axvline(2, linestyle='--', color='k')
ax.axvline(10, linestyle='--', color='k')

ax.text(2, 0.5, "SENDER", ha='center', fontsize=12, fontweight='bold')
ax.text(10, 0.5, "RECEIVER", ha='center', fontsize=12, fontweight='bold')


def draw_text(x, y, text, **kwargs):
    style = {
        'ha': 'center',
        'va': 'center',
        'fontsize': 10
    }
    style.update(kwargs)
    
    ax.text(x, y, text, **style)


ax.plot([2, 10], [1, 2], 'g-')
ax.plot(10, 2, 'g>')
draw_text(6, 1.5, "Frame 1")
ax.plot([10, 2], [2, 3], 'b-')
ax.plot(2, 3, 'b<')
draw_text(6, 2.5, "ACK 2")

ax.plot([2, 10], [3, 4], 'g-')
ax.plot(10, 4, 'g>')
draw_text(6, 3.5, "Frame 2")
ax.plot([10, 2], [4, 5], 'b-')
ax.plot(2, 5, 'b<')
draw_text(6, 4.5, "ACK 3")

ax.plot([2, 8], [5, 6], 'r--')
draw_text(5, 5.5, "Frame 3 (Lost)", color='r')

draw_text(8, 6, "X", color='r', fontsize=14, fontweight='bold')

ax.plot([2, 2], [5, 7], 'k:', label="Timeout")
draw_text(1.5, 6, "Timeout", rotation=90)

ax.plot([2, 10], [7, 8], 'g-')
ax.plot(10, 8, 'g>')
draw_text(6, 7.5, "Re-send Frame 3")
ax.plot([10, 2], [8, 9], 'b-')
ax.plot(2, 9, 'b<')
draw_text(6, 8.5, "ACK 4")


ax.plot([2, 10], [9, 10], 'g-')
ax.plot(10, 10, 'g>')
draw_text(6, 9.5, "Frame 4")

ax.plot([10, 4], [10, 11], 'r--')
draw_text(7, 10.5, "ACK 5 (Lost)", color='r')

draw_text(4, 11, "X", color='r', fontsize=14, fontweight='bold')

ax.plot([2, 2], [9, 11], 'k:', label="Timeout")
draw_text(1.5, 10, "Timeout", rotation=90)

ax.plot([2, 10], [11, 12], 'g-')
ax.plot(10, 12, 'g>')
draw_text(6, 11.5, "Re-send Frame 4")
draw_text(10.5, 12, "(Duplicate,\nReceiver ACKs)", fontsize=8)
ax.plot([10, 2], [12, 13], 'b-')
ax.plot(2, 13, 'b<')
draw_text(6, 12.5, "ACK 5")


ax.plot([2, 10], [13, 14], 'g-')
ax.plot(10, 14, 'g>')
draw_text(6, 13.5, "Frame 5")
ax.plot([10, 2], [14, 15], 'b-')
ax.plot(2, 15, 'b<')
draw_text(6, 14.5, "ACK 6")


ax.set_xticks([])
ax.set_yticks([])
plt.grid(False)
plt.show()

print("Diagram generation complete.")
