import pandas as pd 
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt


df = pd.read_csv('Customer Churn.csv')
print(df)

df["TotalCharges"] = df["TotalCharges"].replace(" ","0") #replacing blanks with 0
df["TotalCharges"] = df["TotalCharges"].astype("float") #changing datatype of totalcharges into float
df.info()
df.isnull().sum() 
df['customerID'].duplicated().sum()
def conv(value):  #converted 0 and 1 value of seniorcetizen into yes and no to make easire to understand
    if value == 1:
        return "yes"
    else:
        return"no"
df['SeniorCitizen'] = df["SeniorCitizen"].apply(conv)
df.head(30)

ax = sns.countplot(x = 'Churn', data = df)
plt.title("Count of customer by churn")

ax.bar_label(ax.containers[0])
plt.show()
gb = df.groupby("Churn").agg({'Churn':"count"})
plt.pie(gb['Churn'], labels = gb.index, autopct = "%1.2f%%")
plt.title("Percentage of Churnder Customer", fontsize = 10)
plt.show() #from given pie chart we can conclude that 26.54% of our customers have churned out
           #now lets explore the reaason behind it



plt.figure(figsize = (4,4))
sns.countplot(x = "gender", data = df, hue = "Churn")
plt.title("churn by gender")
plt.show()



# Calculate counts
counts = df.groupby(['SeniorCitizen', 'Churn']).size().unstack().fillna(0)

# Convert counts to percentages (row-wise)
percentages = counts.div(counts.sum(axis=1), axis=0) * 100

# Plot
plt.figure(figsize=(6, 6))
bottom = [0] * len(percentages)

for churn_value in percentages.columns:
    plt.bar(percentages.index, percentages[churn_value], bottom=bottom, label=churn_value)
    bottom = bottom + percentages[churn_value]

# Add percentage labels
for i, index in enumerate(percentages.index):
    y_offset = 0
    for churn_value in percentages.columns:
        height = percentages.loc[index, churn_value]
        plt.text(i, y_offset + height / 2, f'{height:.1f}%', ha='center', va='center', fontsize=9)
        y_offset += height

plt.xticks([0, 1], labels=["Not Senior", "Senior"])
plt.xlabel("SeniorCitizen")
plt.ylabel("Percentage")
plt.title("Churn by SeniorCitizen (Stacked Percentage)")
plt.legend(title="Churn", )
plt.legend(title = 'churn', bbox_to_anchor = (0.9,0.9))
plt.tight_layout()
plt.show() #compatative a greater percentage of seniorcitizen category have churned 



plt.figure(figsize = (9,4))
sns.histplot(x = "tenure", data =df , bins = 72, hue = "Churn")
plt.show() #people who have used our serveices for along time have stayed and people who have used our services for 1 and 2 month have churned


plt.figure(figsize = (4,4))
ax = sns.countplot(x= "Contract", data = df, hue = "Churn")
ax.bar_label(ax.containers[0])
plt.title("count of customer by contract")
plt.show() # people how have month to month are like to churn from those who have one or two years to contract




#Clean column names
df.columns = df.columns.str.strip()

# Relevant columns to plot
columns = [
    "PhoneService", "MultipleLines", "InternetService",
    "OnlineSecurity", "DeviceProtection", "TechSupport",
    "StreamingTV", "StreamingMovies"
]

# Create subplots
fig, axes = plt.subplots(nrows=3, ncols=3, figsize=(15, 12))
axes = axes.flatten()

for i, col in enumerate(columns):
    sns.countplot(data=df, x=col, ax=axes[i], hue="Churn")
    axes[i].set_title(f'Count of {col}', pad=15)  # 🔁 Add padding below title
    axes[i].set_xlabel('')
    axes[i].set_ylabel('Count')
    
    # Force horizontal labels with space
    axes[i].set_xticklabels(axes[i].get_xticklabels(), rotation=0, ha='center', fontsize=9)

# Remove unused subplot
if len(columns) < len(axes):
    for j in range(len(columns), len(axes)):
        fig.delaxes(axes[j])

# Adjust layout with extra vertical space
plt.tight_layout(pad=3.0)  # 🔁 Increase pad to prevent overlap
plt.show() #Customers without internet services (e.g., no streaming, tech support, or online security) have significantly lower churn rates. Conversely, those with fiber optic internet and no device protection or online security are more likely to churn. Having phone service or multiple lines appears slightly correlated with lower churn.


plt.figure(figsize = (6,4))
ax = sns.countplot(x= "PaymentMethod", data = df, hue = "Churn")
ax.bar_label(ax.containers[0])
ax.bar_label(ax.containers[1])
plt.xticks(rotation = 5)
plt.title("churned customer by PaymentMethod")
plt.show() #customer is likey to churn when he is using elcetronic check as a payment method
