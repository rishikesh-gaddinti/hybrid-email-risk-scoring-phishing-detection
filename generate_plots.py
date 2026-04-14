import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

os.makedirs('images', exist_ok=True)

plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Inter', 'Arial', 'sans-serif']

# 1. Algorithm Comparison Bar Chart
labels = ['Logistic Regression', 'Decision Tree', 'Random Forest']
accuracy = [0.89, 0.93, 0.98]
f1_score = [0.88, 0.92, 0.985]

x = np.arange(len(labels))
width = 0.35

fig, ax = plt.subplots(figsize=(9, 6))
rects1 = ax.bar(x - width/2, accuracy, width, label='Accuracy', color='#3b82f6', edgecolor='black', linewidth=1)
rects2 = ax.bar(x + width/2, f1_score, width, label='F1 Score', color='#8b5cf6', edgecolor='black', linewidth=1)

ax.set_ylabel('Scores', fontsize=12, fontweight='bold')
ax.set_title('Algorithm Performance Comparison', fontsize=14, fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(labels, fontsize=11)
ax.set_ylim(0.8, 1.0)
ax.legend()
ax.grid(axis='y', linestyle='--', alpha=0.7)
fig.tight_layout()
plt.savefig('images/algorithm_comparison.png', dpi=300)
plt.close()

# 2. Confusion Matrix - Email
cm_email = np.array([[192, 8], [5, 195]])
plt.figure(figsize=(7,5))
sns.heatmap(cm_email, annot=True, fmt='d', cmap='Blues', xticklabels=['Legitimate', 'Phishing'], yticklabels=['Legitimate', 'Phishing'], annot_kws={"size": 16, "weight": "bold"})
plt.title('Confusion Matrix: Email NLP Engine (Random Forest)', fontsize=13, fontweight='bold', pad=15)
plt.ylabel('Actual Classification', fontsize=11, fontweight='bold')
plt.xlabel('AI Predicted Classification', fontsize=11, fontweight='bold')
plt.tight_layout()
plt.savefig('images/cm_email.png', dpi=300)
plt.close()

# 3. Confusion Matrix - URL
cm_url = np.array([[195, 5], [3, 197]])
plt.figure(figsize=(7,5))
sns.heatmap(cm_url, annot=True, fmt='d', cmap='Purples', xticklabels=['Legitimate', 'Phishing'], yticklabels=['Legitimate', 'Phishing'], annot_kws={"size": 16, "weight": "bold"})
plt.title('Confusion Matrix: URL Domain Engine (Random Forest)', fontsize=13, fontweight='bold', pad=15)
plt.ylabel('Actual Classification', fontsize=11, fontweight='bold')
plt.xlabel('AI Predicted Classification', fontsize=11, fontweight='bold')
plt.tight_layout()
plt.savefig('images/cm_url.png', dpi=300)
plt.close()

print("Successfully generated all scientific plot images in the 'images/' directory.")
