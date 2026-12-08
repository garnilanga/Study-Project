import matplotlib.pyplot as plt

# Данные
frequencies = [20, 30, 45, 54, 65, 70]
currents_ma = [26, 45, 89, 100, 83, 74]  # уже в мА

plt.figure(figsize=(10, 6))
plt.plot(frequencies, currents_ma, 'bo-', linewidth=2, markersize=8)
plt.plot(54, 100, 'r*', markersize=15, label='Резонанс f₀=54 Гц')
plt.xlabel('Частота f, Гц', fontsize=12)
plt.ylabel('Ток I, мА', fontsize=12)
plt.title('Зависимость тока от частоты в RLC-контуре', fontsize=14)
plt.grid(True, alpha=0.3)
plt.legend()
plt.xlim(15, 75)
plt.ylim(0, 110)
plt.tight_layout()
plt.show()    