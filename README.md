# Python Run Engine Enhancement

This project enhances the Python Run Engine by including **core libraries** needed for real-world data analysis, visualization, and machine learning tasks.

---

## 🚀 Pre-installed Core Libraries
- **pandas** → data manipulation & analysis  
- **numpy** → numerical computing  
- **scikit-learn** → machine learning  
- **matplotlib** → data visualization  
- **seaborn** → statistical visualization  

---

## 📦 Setup Instructions

### 1. Create Virtual Environment
```bash
python -m venv pycore-env
```

### 2. Activate Virtual Environment
- **Windows (PowerShell):**
```bash
.\pycore-env\Scripts\activate
```
- **Linux/macOS:**
```bash
source pycore-env/bin/activate
```

### 3. Install Dependencies
```bash
pip install pandas numpy scikit-learn matplotlib seaborn
```

(Optional: install specific versions for stability)
```bash
pip install pandas==2.2.2 numpy==1.26.4 scikit-learn==1.5.1 matplotlib==3.9.0 seaborn==0.13.2
```

---

## 🖥️ Running the Example Program

Run the demo script:

```bash
python enhanced_core_test_fixed.py
```

This script demonstrates:
1. **Data Generation** with numpy  
2. **Data Storage** with pandas (CSV export)  
3. **Visualization** with matplotlib & seaborn  
4. **Machine Learning** with scikit-learn (Linear Regression)  

---

## 📊 Outputs
Running the script will generate:

- `sample_data.csv` → synthetic dataset  
- `scatterplot.png` → data visualization  
- `prediction.png` → model predictions vs actual  
- `README.md` → documentation  

---

## ⚠️ Error Handling
If a required library is missing, the script will show a clear error message with a pip install suggestion. Example:

```
❌ pandas is not installed. Please run: pip install pandas
```

---

## ✨ Benefits
- Enables richer functionality in Python Run Engine  
- Simplifies workflows for **data analysis, ML, and visualization**  
- Provides built-in **documentation and examples**  
