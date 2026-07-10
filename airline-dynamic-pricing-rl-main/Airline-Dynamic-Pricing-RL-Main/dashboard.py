import numpy as np
import matplotlib.pyplot as plt

# ---------------------------
# Sample Data
# ---------------------------
np.random.seed(42)

episodes = np.arange(1, 2001)

fixed = 77000 + np.sin(episodes/50)*2000 + np.random.normal(0,700,len(episodes))
discount = 75000 + np.cos(episodes/40)*2200 + np.random.normal(0,700,len(episodes))
q_learning = 69000 + np.sin(episodes/30)*4200 + np.random.normal(0,900,len(episodes))
dqn = 75500 + np.sin(episodes/25)*1800 + np.random.normal(0,700,len(episodes))

agents = ["Fixed Price","Discount","Q-Learning","DQN"]
revenue = [77125,75130,70575,74115]
improvement = [0.2,-1.0,-4.2,-3.0]

colors = ["#ff5c77","#ffd43b","#4CAF50","#4A90E2"]

# ---------------------------
# Dashboard
# ---------------------------
fig = plt.figure(figsize=(15,9), facecolor="#111111")
fig.suptitle("✈ Airline Dynamic Pricing — AI Results",
             fontsize=20, color="white", fontweight="bold")

# ---------------------------
# Top Line Chart
# ---------------------------
ax1 = plt.subplot2grid((2,2),(0,0), colspan=2)
ax1.set_facecolor("#111111")

ax1.plot(episodes,fixed,color=colors[0],label="Fixed Price",linewidth=2)
ax1.plot(episodes,discount,color=colors[1],label="Discount",linewidth=2)
ax1.plot(episodes,q_learning,color=colors[2],label="Q-Learning",linewidth=2)
ax1.plot(episodes,dqn,color=colors[3],label="DQN",linewidth=2)

ax1.set_title("How AI Gets Smarter Over Time",
              color="white",fontsize=15,fontweight="bold")
ax1.set_xlabel("Episode",color="white")
ax1.set_ylabel("Revenue ₹",color="white")
ax1.tick_params(colors="white")
ax1.grid(alpha=0.3,linestyle="--")

leg=ax1.legend(facecolor="#222222")
for t in leg.get_texts():
    t.set_color("white")

# ---------------------------
# Revenue Comparison
# ---------------------------
ax2 = plt.subplot2grid((2,2),(1,0))
ax2.set_facecolor("#111111")

bars=ax2.bar(agents,revenue,color=colors,width=0.6)

ax2.set_title("Who Earns Most Revenue?",
              color="white",fontsize=14,fontweight="bold")
ax2.set_ylabel("Avg Revenue ₹",color="white")
ax2.tick_params(colors="white")
ax2.grid(axis="y",alpha=0.3)

for b in bars:
    h=b.get_height()
    ax2.text(b.get_x()+b.get_width()/2,
             h+200,
             f"₹{h:,.0f}",
             ha="center",
             color="white",
             fontweight="bold")

# ---------------------------
# Improvement Chart
# ---------------------------
ax3 = plt.subplot2grid((2,2),(1,1))
ax3.set_facecolor("#111111")

bars2=ax3.bar(agents,improvement,color=colors,width=0.6)

ax3.axhline(0,color="white")
ax3.set_title("How Much Each Agent Improved?",
              color="white",fontsize=14,fontweight="bold")
ax3.set_ylabel("Improvement %",color="white")
ax3.tick_params(colors="white")
ax3.grid(axis="y",alpha=0.3)

for b in bars2:
    h=b.get_height()
    ax3.text(b.get_x()+b.get_width()/2,
             h+(0.1 if h>=0 else -0.3),
             f"{h:+.1f}%",
             ha="center",
             color="white",
             fontweight="bold")

plt.tight_layout(rect=[0,0,1,0.95])
plt.show()

# Save dashboard
plt.savefig('dashboard.png',
                dpi=150,
                bbox_inches='tight',
                facecolor='#0D1117')
    
print("Dashboard saved!")