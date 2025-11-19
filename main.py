import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
from scipy.interpolate import griddata
import os

# Configurações
gerarMalhaSobreposta = True
modoComparacaoDireta = False

# Gerando Matriz da Imagem
imgCaminho = os.path.join("imgs", "ravenaInTheBox.jpg")
img = Image.open(imgCaminho).convert("RGB")
imgMatrizRGB = np.array(img)

print(imgMatrizRGB)

# Plano complexo
h, w, _ = imgMatrizRGB.shape
x = np.linspace(-2, 2, w)
y = np.linspace(-2, 2, h)
xGrade, yGrade = np.meshgrid(x, y)
zPlano = xGrade + 1j * yGrade

# Função complexa
epsilon = 1e-6
zFuncao = np.sin(zPlano) + epsilon             # Compressão periférica
funcaoStr = "sen(z) + cos(z)"

# Transformação
u = np.real(zFuncao)
v = np.imag(zFuncao)
coordsOriginal = np.stack((xGrade.ravel(), yGrade.ravel()), axis=-1)
coordsTransformadas = np.stack((u.ravel(), v.ravel()), axis=-1)

# Interpolação
imgTransformada = np.zeros_like(imgMatrizRGB)
for i in range(3):
    canal = imgMatrizRGB[..., i].ravel()
    interpolado = griddata(coordsTransformadas, canal, coordsOriginal, method='linear', fill_value=0)
    imgTransformada[..., i] = interpolado.reshape((h, w))

# Plotagem
fig, axs = plt.subplots(1, 2, figsize=(14, 7))

# Imagem original
axs[0].imshow(imgMatrizRGB, extent=[-2, 2, -2, 2])
axs[0].set_title("Imagem Original")
if gerarMalhaSobreposta:
    for i in range(0, xGrade.shape[0], 20):
        axs[0].plot(xGrade[i, :], yGrade[i, :], color='red', linewidth=0.5)
    for j in range(0, xGrade.shape[1], 20):
        axs[0].plot(xGrade[:, j], yGrade[:, j], color='red', linewidth=0.5)
    axs[0].set_xlabel("Re(z)")
    axs[0].set_ylabel("Im(z)")
    axs[0].set_aspect("equal", adjustable="box")
    axs[0].grid(True)
else:
    axs[0].axis("off")

# Imagem transformada
axs[1].imshow(imgTransformada.astype(np.uint8),
              extent=[-2, 2, -2, 2] if modoComparacaoDireta else [
                  u.min(), u.max(), v.min(), v.max()])
axs[1].set_title(fr"Transformada $f(z) = {funcaoStr}$")
if gerarMalhaSobreposta:
    for i in range(0, u.shape[0], 20):
        axs[1].plot(u[i, :], v[i, :], color='red', linewidth=0.5)
    for j in range(0, u.shape[1], 20):
        axs[1].plot(u[:, j], v[:, j], color='red', linewidth=0.5)
    axs[1].set_xlabel("Re(f(z))")
    axs[1].set_ylabel("Im(f(z))")

    if modoComparacaoDireta:
        axs[1].set_xlim(-2, 2)
        axs[1].set_ylim(-2, 2)
    else:
        axs[1].set_xlim(u.min(), u.max())
        axs[1].set_ylim(v.min(), v.max())

    axs[1].set_aspect("equal", adjustable="box")
    axs[1].grid(True)
else:
    axs[1].axis("off")

plt.tight_layout(rect=[0, 0, 1, 0.95])  # 🛠️ espaço extra para o título
plt.show()