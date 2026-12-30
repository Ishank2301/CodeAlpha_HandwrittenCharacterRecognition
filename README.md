# ✍️ Handwritten Character Recognition using CNN

**[Live application](https://ishank-digit-reader.vercel.app/)** · [Database health](https://ishank-digit-reader.vercel.app/api/health)

The production client calls FastAPI on its own HTTPS origin. It reads the indexed trained model from an immutable SQLite database. The hosted release stores no submissions or predictions. Refresh the database by rebuilding the release when the source changes. No environment credentials are needed.

Install `requirements-api.txt`, run `python prepare_release.py ../server-release` with a new destination, then run `python -m uvicorn main:app` from that directory to preview. Deploy only that directory to the existing Vercel project. The database, client and API ship together.

## Self-hosted service

Only 64 downsampled pixel intensities go to the Python digits classifier. This uses the exported scikit-learn model. It does not serve the separate TensorFlow networks. SQLite stores daily totals for up to 31 days. It does not store individual requests or responses.

Use Python 3.12. Run `python -m pip install -r requirements-api.txt`, then `python -m uvicorn service:app --no-access-log`. Visit [the client](http://127.0.0.1:8000/) and [database health](http://127.0.0.1:8000/api/health). The client uses same-origin API routes. It has no offline fallback.

For hosting, build `Dockerfile.service` and mount a writable persistent volume at `/data` owned by UID 10001. Set `APP_DB` to the database path and `PORT` to the listening port. Use HTTPS, enforce a request body limit and rate limits at the proxy, disable request body logging, and keep separate storage per environment. No credentials belong in client files.

## Legacy browser version and training notes

The previous Pages link below serves the static version. It is separate from the server build.

**[Static version](https://ishank2301.github.io/CodeAlpha_HandwrittenCharacterRecognition/)**

Use the browser digit pad without uploading images or configuring environment variables. Serve `web/` with `python -m http.server 8000 --directory web`. To retrain this lightweight model, install scikit-learn and run `python train_demo.py`. The browser uses logistic regression on the [scikit-learn digits dataset](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_digits.html) from UCI. Its example is a held-out seven. The separate TensorFlow app requires the MNIST and EMNIST checkpoints produced by the notebooks.


A Deep Learning project that recognizes handwritten digits and characters using Convolutional Neural Networks (CNNs). The model is trained on benchmark datasets such as MNIST and EMNIST and can be deployed through a Streamlit web application for real-time predictions.

## 📌 Project Overview

Handwritten Character Recognition (HCR) is a computer vision task that involves identifying handwritten digits or alphabets from images. This project leverages image preprocessing techniques and Convolutional Neural Networks (CNNs) to classify handwritten characters with high accuracy.

The system can be extended to recognize complete words and sentences using sequence models such as CRNN (Convolutional Recurrent Neural Networks).

---

## 🎯 Objective

To build a robust handwritten character recognition system capable of:

* Recognizing handwritten digits (0-9)
* Recognizing handwritten alphabets (A-Z, a-z)
* Predicting characters from uploaded images
* Demonstrating predictions through an interactive Streamlit application

---

## 🧠 Model Architecture

The project uses a Convolutional Neural Network (CNN) consisting of:

* Convolution Layers
* ReLU Activation
* Max Pooling
* Batch Normalization
* Dropout
* Fully Connected Layers
* Softmax Output Layer

Example Architecture:

Input Image (28×28)
↓
Conv2D → ReLU
↓
MaxPool
↓
Conv2D → ReLU
↓
MaxPool
↓
Flatten
↓
Dense Layer
↓
Dropout
↓
Output Layer

---

## 📊 Dataset

### MNIST

* 70,000 handwritten digit images
* 28×28 grayscale images
* Classes: 0–9

### EMNIST

* Extended MNIST dataset
* Handwritten letters and digits
* Multiple splits available:

  * Letters
  * Balanced
  * ByClass
  * Digits

Dataset Sources:

* https://www.kaggle.com/datasets
* https://www.nist.gov/itl/products-and-services/emnist-dataset

---

## 🛠️ Tech Stack

### Deep Learning

* TensorFlow / Keras
* NumPy
* Pandas

### Visualization

* Matplotlib
* Seaborn

### Deployment

* Streamlit

### Development

* Google Colab
* Kaggle Notebooks
* VS Code

---

## 📂 Project Structure

```text
Handwritten-Character-Recognition/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── EDA.ipynb
│   └── Training.ipynb
│
├── models/
│   └── handwritten_characters_cnn.keras
│
├── src/
│   ├── preprocess.py
│   ├── train.py
│   ├── predict.py
│   └── utils.py
│
├── app.py
│
├── images/
│   ├── demo.png
│   └── architecture.png
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

Clone Repository

```bash
git clone https://github.com/yourusername/Handwritten-Character-Recognition.git

cd Handwritten-Character-Recognition
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate Environment

Windows

```bash
venv\Scripts\activate
```

Linux/Mac

```bash
source venv/bin/activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🚀 Training

```bash
python src/train.py
```

For local training in VS Code on Windows:

```bash
python -m venv myenv
myenv\Scripts\activate
pip install -r requirements.txt
python src/train.py
```

The first run downloads and prepares MNIST digits and `emnist/letters`
automatically inside `data/raw/`. You do not need to download either dataset
manually. The best model is saved as `models/handwritten_characters_cnn.keras`.

To test one image or launch the local web app:

```bash
python src/predict.py path\to\character.png
streamlit run app.py
```

or train directly using:

* Google Colab
* Kaggle Notebook
* VS Code Jupyter

The trained model will be saved inside:

```text
models/handwritten_characters_cnn.keras
```

---

## 🖥️ Running Streamlit App

```bash
streamlit run app.py
```

Features:

* Upload handwritten image
* Predict character
* Display confidence score
* Visualization of prediction

---

## 📈 Evaluation Metrics

* Accuracy
* Precision
* Recall
* F1 Score
* Confusion Matrix

Expected Performance:

| Dataset | Accuracy |
| ------- | -------- |
| MNIST   | 98%+     |
| EMNIST  | 90–95%   |

---

## 🔮 Future Improvements

* Word Recognition
* Sentence Recognition
* CRNN Architecture
* Transformer-Based OCR
* Real-Time Camera Input
* ONNX/TensorRT Optimization

---

## 📷 Demo

Add screenshots of:

* Training Results
* Streamlit Interface
* Prediction Examples

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome.

Feel free to fork the repository and submit pull requests.

---

## 📜 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

Ishank Mishra

Machine Learning | Deep Learning | AI Enthusiast

If you found this project useful, consider giving it a ⭐ on GitHub.
