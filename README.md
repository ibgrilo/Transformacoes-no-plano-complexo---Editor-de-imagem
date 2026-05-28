# Complex Plane Transformations - Image Editor

Application that visualizes complex function transformations applied to images, showing how different mathematical functions distort two-dimensional space.

## 📋 Description

This project applies complex plane transformations to digital images, allowing you to visualize how complex mathematical functions "deform" an image. The result is presented side by side: original image and transformed image, with overlaid grids showing the space distortion.

## 🎯 Features

- Application of complex functions to images
- Comparative visualization (before/after)
- Reference grid overlay to visualize distortions
- Linear interpolation for pixel mapping
- Support for multiple mathematical functions

## 🚀 How to Use

### Prerequisites

```bash
pip install numpy matplotlib pillow scipy
```

### Execution

1. Place your image in the `imgs/` folder
2. Run the script:

```bash
python main.py
```

## ⚙️ Configuration

### Change the Transformation Function

At line 28, modify the `zFuncao` variable:

```python
# Examples:
zFuncao = z**2                    # Quadratic (spiral)
zFuncao = 1/z                     # Inversion
zFuncao = np.exp(z)               # Exponential
zFuncao = np.log(z + epsilon)     # Logarithmic
zFuncao = np.cos(z)               # Cosine
zFuncao = np.tan(z)               # Tangent
zFuncao = np.sqrt(z + epsilon)    # Square root
```

### Adjust Zoom (lines 21-22)

```python
x = np.linspace(-5, 5, w)    # Zoom out
x = np.linspace(-1, 1, w)    # Zoom in
```

### Visual Settings (lines 8-9)

```python
gerarMalhaSobreposta = True   # Show/hide grid
modoComparacaoDireta = False  # Same scale on both plots
```

### Grid Density (lines 53, 55, 70, 72)

```python
for i in range(0, xGrade.shape[0], 10):  # Denser grid
for i in range(0, xGrade.shape[0], 50):  # Sparser grid
```

## 📊 How It Works

1. **Loading**: Image is converted to RGB matrix
2. **Mapping**: Each pixel is associated with a complex number (z = x + yi)
3. **Transformation**: Complex function f(z) is applied
4. **Interpolation**: Colors are remapped to new positions
5. **Visualization**: Displays original and transformed with reference grids

## 📁 Project Structure

```
📦 Complex Plane Transformations
├── 📜 main.py              # Main script
├── 📂 imgs/                # Images folder
│   └── 🖼️ ravenaInTheBox.jpg
└── 📄 README.md
```

## 🔬 Function Examples

| Function | Visual Effect |
|----------|---------------|
| `z**2` | Spiral, angular duplication |
| `1/z` | Inversion, turns inside out |
| `exp(z)` | Exponential expansion |
| `log(z)` | Logarithmic compression |
| `sin(z)` | Periodic undulation |
| `tan(z)` | Intense distortion with poles |

## 🛠️ Technologies

- **Python 3.x**
- **NumPy**: Array operations and complex numbers
- **Matplotlib**: Graphical visualization
- **Pillow**: Image processing
- **SciPy**: Data interpolation

## 📝 Notes

- The `epsilon` parameter prevents division by zero in functions like `log(z)` and `1/z`
- Linear interpolation may generate artifacts in very extreme transformations
- Larger images may take longer to process

## 🤝 Contributing

Feel free to experiment with different functions and share your results!

## 📄 License

Open source project for educational purposes.

---

**Author**: Igor Grilo  
**GitHub**: [@ibgrilo](https://github.com/ibgrilo)
