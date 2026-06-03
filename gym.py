
# coding: utf-8

# In[1]:



import numpy as np
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt
import seaborn as sns

import os
for dirname, _, filenames in os.walk('/kaggle/input'):
    for filename in filenames:
        print(os.path.join(dirname, filename))



df = pd.read_csv(r"C:\gym\megaGymDataset.csv")
df.head()


# In[2]:


df.columns = df.columns.str.replace('Unnamed: 0', 'index')
df.tail()


# In[3]:


df.isnull().sum()


# In[4]:


df.info()


# In[5]:


count_exercises = df.groupby(['BodyPart']).count()
count_exercises


# In[6]:


count_exercises= count_exercises.sort_values(by='index', ascending= False)
fig = px.bar(count_exercises, x=count_exercises.index, y='index')
fig.show()


# In[7]:


beginner = df[df.Level == 'Beginner']
beginner


# In[8]:


body_only =beginner[beginner.Equipment == 'Body Only']
body_only


# In[9]:


beginner_bodyOnly = body_only.groupby(['BodyPart']).count()
beginner_bodyOnly= beginner_bodyOnly.sort_values(by='index')
fig = px.bar(beginner_bodyOnly, x=beginner_bodyOnly.index, y='index', color ='index')
fig.show()


# In[10]:


bodyPart_dist=df.groupby(['Type','BodyPart']).count()
bodyPart_dist


# In[11]:


allTypes =(df["Type"].unique())
len(allTypes)


# In[12]:


typeDfs = []
for i in range(7):
    typeDfs.append(bodyPart_dist.iloc[bodyPart_dist.index.get_level_values('Type') == allTypes[i]])


# In[14]:


from plotly.subplots import make_subplots
import plotly.graph_objects as go

fig = make_subplots(
    rows=4, cols=2,
    specs=[[{"type": "domain"},{"type": "domain"}],
           [{"type": "domain"},{"type": "domain"}],
           [{"type": "domain"},{"type": "domain"}],
           [{"type": "domain"},{"type": "domain"}],
          ])

fig.add_trace(go.Pie(values=typeDfs[0]['index'].values, title=allTypes[0], labels=typeDfs[0].index,marker=dict(colors=['#100b','#f00560'], line=dict(color='#FFFFFF', width=2.5))),
              row=1, col=1)
    
fig.add_trace(go.Pie(values=typeDfs[1]['index'].values, title=allTypes[1], labels=typeDfs[1].index,marker=dict(colors=['#100b','#f00560'], line=dict(color='#FFFFFF', width=2.5))),
              row=1, col=2)
fig.add_trace(go.Pie(values=typeDfs[2]['index'].values, title=allTypes[2], labels=typeDfs[2].index,marker=dict(colors=['#100b','#f00560'], line=dict(color='#FFFFFF', width=2.5))),
              row=2, col=1)
fig.add_trace(go.Pie(values=typeDfs[3]['index'].values, title=allTypes[3],labels=typeDfs[3].index,marker=dict(colors=['#100b','#f00560'], line=dict(color='#FFFFFF', width=2.5))),
              row=2, col=2)
fig.add_trace(go.Pie(values=typeDfs[4]['index'].values, title=allTypes[4], labels=typeDfs[4].index,marker=dict(colors=['#100b','#f00560'], line=dict(color='#FFFFFF', width=2.5))),
              row=3, col=1)
fig.add_trace(go.Pie(values=typeDfs[5]['index'].values, title=allTypes[5], labels=typeDfs[5].index,marker=dict(colors=['#100b','#f00560'], line=dict(color='#FFFFFF', width=2.5))),
              row=3, col=2)
fig.add_trace(go.Pie(values=typeDfs[6]['index'].values, title=allTypes[6], labels=typeDfs[6].index,marker=dict(colors=['#100b','#f00560'], line=dict( width=2.5))),
              row=4, col=1)
fig.update_layout(height=900, showlegend=False)
fig.update_layout(height=1200, showlegend=False)


# In[15]:


level_counts=df.groupby(['Level']).count()
level_counts


# In[16]:


explode = (0, 0.1, 0) 

fig1, ax1 = plt.subplots(figsize=(7, 7))
ax1.pie(level_counts.Title, explode=explode, labels=level_counts.index, autopct='%1.1f%%',
        shadow=True, startangle=90)
ax1.axis('equal')
plt.figure(figsize=(1,1))

plt.show()


# In[17]:


equip_data=df.groupby(['Equipment']).count()
equip_data


# In[18]:


fig, ax = plt.subplots()

ax.bar(equip_data.index, equip_data.Title)

ax.set_ylabel('Count of exercises')
ax.set_title('Exercise names')
plt.xticks(rotation=45, ha='right')

plt.show()


# In[19]:


chest_exer= df[df['BodyPart']=='Chest'].sort_values(by='Rating',ascending=False)
chest_exer_best =chest_exer[chest_exer['Type']=='Strength'].head(5)

chest_exer_worst= df[df['BodyPart']=='Chest'].sort_values(by='Rating',ascending=True)
chest_exer_worst =chest_exer_worst[chest_exer_worst['Type']=='Strength'].head(5)

     
plt.bar(chest_exer_best.Title,chest_exer_best.Rating,color='b', label = 'Top 5')
plt.bar(chest_exer_worst.Title,chest_exer_worst.Rating,color='y', label = 'Bottom 5')
plt.xticks(rotation=45, ha='right')
 
plt.xlabel("Ranking")
plt.ylabel("Rating")
plt.title("Top 5 and bottom 5 rated chest exercises")
plt.legend()
plt.show()


# In[20]:


options = ['Lats','Lower Back','Middle Back']
back_exer= df[df['BodyPart'].isin(options)].sort_values(by='Rating',ascending=False)
back_exer_best =back_exer[back_exer['Type']=='Strength'].head(5)

back_exer_worst= df[df['BodyPart'].isin(options)].sort_values(by='Rating',ascending=True)
back_exer_worst =back_exer_worst[back_exer_worst['Type']=='Strength'].head(5)

     
plt.bar(back_exer_best.Title,back_exer_best.Rating,color='g', label = 'Top 5')
plt.bar(back_exer_worst.Title,back_exer_worst.Rating,color='m', label = 'Bottom 5')
plt.xticks(rotation=45, ha='right')
 
plt.xlabel("Ranking")
plt.ylabel("Rating")
plt.title("Top 5 and bottom 5 rated back exercises")
plt.legend()
plt.show()


# In[21]:


leg_exer= df[df['BodyPart']=='Quadriceps'].sort_values(by='Rating',ascending=False)
leg_exer_best =leg_exer[leg_exer['Type']=='Strength'].head(5)
leg_exer_best


# In[22]:


leg_exer_worst= df[df['BodyPart']=='Quadriceps'].sort_values(by='Rating',ascending=True)
leg_exer_worst =leg_exer_worst[leg_exer_worst['Type']=='Strength'].head(5)
leg_exer_worst


# In[23]:


plt.bar(leg_exer_best.Title,leg_exer_best.Rating, label = 'Top 5')
plt.bar(leg_exer_worst.Title,leg_exer_worst.Rating, label = 'Bottom 5')
plt.xticks(rotation=45, ha='right')
 
plt.xlabel("Ranking")
plt.ylabel("Rating")
plt.title("Top 5 and bottom 5 rated quad exercises")
plt.legend()
plt.show()


# In[24]:


glute_exer= df[df['BodyPart']=='Glutes'].sort_values(by='Rating',ascending=False)
glute_exer_best =glute_exer[glute_exer['Type']=='Strength'].head(5)

glute_exer_worst= df[df['BodyPart']=='Glutes'].sort_values(by='Rating',ascending=True)
glute_exer_worst =glute_exer_worst[glute_exer_worst['Type']=='Strength'].head(5)

     
plt.bar(glute_exer_best.Title,glute_exer_best.Rating,color='r', label = 'Top 5')
plt.bar(glute_exer_worst.Title,glute_exer_worst.Rating,color='y', label = 'Bottom 5')
plt.xticks(rotation=45, ha='right')
 
plt.xlabel("Ranking")
plt.ylabel("Rating")
plt.title("Top 5 and bottom 5 rated glute exercises")
plt.legend()
plt.show()
