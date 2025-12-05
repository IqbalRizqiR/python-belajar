import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.read_csv('nilai_siswa.csv', sep=';')

data.info()
data.head()
data.describe()

print("Rata-rata:", data['Nilai'].mean())
print("Median:", data['Nilai'].median())
print("Modus:", data['Nilai'].mode()[0])

# mat
matematika = data[data['Matpel'] == 'Matematika']
print(matematika)

# b ing
b_inggris = data[data['Matpel'] == 'Bahasa Inggris']
print(b_inggris)

# Produktif
produktif = data[data['Matpel'] == 'Produktif']
print(produktif)

data.groupby('Matpel')['Nilai'].agg(['max','min'])
rata = data.groupby('Matpel')['Nilai'].mean()
rata.plot(kind='bar')
plt.title('Rata-Rata Nilai per Mapel')
plt.xlabel('Matay Pelajaran')
plt.ylabel('Nilai Rata-Rata')
plt.show()

sns.boxplot(data=data, x='Matpel', y='Nilai', color='red')
plt.title('Sebaran Nilai per Mata Pelajaran')
plt.show()
