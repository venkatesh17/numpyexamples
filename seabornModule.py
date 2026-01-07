import matplotlib.pyplot as plt
import seaborn as sns
sns.distplot([0,1,2,3,4,5, 6, 7,8,9,10, 1,2,3,5,6])
plt.show()

sns.distplot([0, 1, 2, 3, 4, 5], hist=False)
plt.show()