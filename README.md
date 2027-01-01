# ✍️ Handwritten Character Recognition using CNN

**[Live Demo](https://ishank-digit-reader.vercel.app/)** · [Database health](https://ishank-digit-reader.vercel.app/api/health)

The production client calls FastAPI on its own HTTPS origin. It reads the indexed trained model from an immutable SQLite database. The hosted release stores no submissions or predictions. Refresh the database by rebuilding the release when the source changes. No environment credentials are needed.

Install `requirements-api.txt`, run `python prepare_release.py ../server-release` with a new destination, then run `python -m uvicorn main:app` from that directory to preview. Deploy only that directory to the existing Vercel project. The database, client and API ship together.

## Next-stage engineering plan

[Engineering roadmap](ROADMAP.md) · Planned work in delivery order

1. Validate digit preprocessing, model dimensions and drawing resets.
2. Build and test both immutable and writable SQLite services.
3. Compare canvas accuracy and latency with the offline model.
4. Gate handwritten letters on a separately validated model.

## Self-hosted service

Only 64 downsampled pixel intensities go to the Python digits classifier. This uses the exported scikit-learn model. It does not serve the separate TensorFlow networks. SQLite stores daily totals for up to 31 days. It does not store individual requests or responses.

Use Python 3.12. Run `python -m pip install -r requirements-api.txt`, then `python -m uvicorn service:app --no-access-log`. Visit [the client](http://127.0.0.1:8000/) and [database health](http://127.0.0.1:8000/api/health). The client uses same-origin API routes. It has no offline fallback.

For hosting, build `Dockerfile.service` and mount a writable persistent volume at `/data` owned by UID 10001. Set `APP_DB` to the database path and `PORT` to the listening port. Use HTTPS, enforce a request body limit and rate limits at the proxy, disable request body logging, and keep separate storage per environment. No credentials belong in client files.

## Legacy browser version and training notes

The former Pages address redirects to the hosted service. Run the older offline client locally from `web/`.

**Local offline edition**

Use the browser digit pad without uploading images or configuring environment variables. Serve `web/` with `python -m http.server 8000 --directory web`. To retrain this lightweight model, install scikit-learn and run `python train_demo.py`. The browser uses logistic regression on the [scikit-learn digits dataset](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_digits.html) from UCI. Its example is a held-out seven. The separate TensorFlow app requires the MNIST and EMNIST checkpoints produced by the notebooks.


A Deep Learning project that recognizes handwritten digits and characters using Convolutional Neural Networks (CNNs). The model is trained on benchmark datasets such as MNIST and EMNIST and can be deployed through a Streamlit web application for real-time predictions.

## 📌 Project Overview

Handwritten Character Recognition (HCR) is a computer vision task that involves identifying handwritten digits or alphabets from images. This project leverages image preprocessing techniques and Convolutional Neural Networks (CNNs) to classify handwritten characters with high accuracy.

The system can be extended to recognize complete words and sentences using sequence models such as CRNN (Convolutional Recurrent Neural Networks).

---

## 🎯 Objective

To build a robust handwritten character recognition system capable of:

* Recognizing handwritten digits (0-9)
* Recognizing individual letters mapped to uppercase A–Z in the local EMNIST application
* Predicting characters from uploaded images
* Demonstrating predictions through an interactive Streamlit application

---

## 🧠 Model Architecture

The notebook experiments cover the following CNN components. The deployed digit reader uses logistic regression.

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

- `train_demo.py` fits the 8 × 8 digit model and exports `web/model.json`.
- `prepare_release.py` packages the API and client for Vercel.
- `notebooks/MNIST.ipynb` and `notebooks/EMNIST.ipynb` cover the separate CNN experiments.
- `app.py` and `src/predict.py` provide Streamlit inference when local checkpoints exist.

## ⚙️ Installation

Clone Repository

```bash
git clone https://github.com/Ishank2301/CodeAlpha_HandwrittenCharacterRecognition.git

cd CodeAlpha_HandwrittenCharacterRecognition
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

For the hosted digit pad run `python train_demo.py` and rebuild the release in a new directory. The script uses the scikit-learn digits dataset and checks held-out accuracy.

For local CNN experiments use the MNIST and EMNIST notebooks. Export compatible Keras checkpoints to `models/mnist_cnn.keras` and `models/emnist_cnn.keras` respectively. Verify class order and preprocessing against `src/predict.py` before starting Streamlit. Neither checkpoint is bundled with the repository.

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

Record the actual held-out result for each checkpoint. The CNN experiments and the hosted digit pad use different input dimensions and evaluation sets.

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

## Container release

Run `docker compose --profile activity --profile immutable up --build --wait` with BuildKit. Port 8000 uses a named volume for daily counts only. Port 8001 runs a read-only indexed model with no activity storage. Both run as UID 10001. Use `python check_browser.py http://127.0.0.1:8001` with Playwright and Chrome. Stop with `docker compose --profile activity --profile immutable down`. Add `-v` only to discard a disposable test volume.

Push and pull requests run CI in GitHub Actions. To publish from the default branch, protect the production environment with reviewers, set VERCEL_TOKEN as a secret and VERCEL_ORG_ID and VERCEL_PROJECT_ID as environment variables, then manually dispatch Verify release. This builds a fresh allowlisted directory and checks Vercel preview health before production. Keep the client and SQLite catalog together. If a prediction or health probe fails, use Vercel rollback to restore the previous deployment.
