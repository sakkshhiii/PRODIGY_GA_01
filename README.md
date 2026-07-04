
# 🤖 PRODIGY_GA_01 – Tony Stark GPT-2 Dialogue Generator

A fine-tuned GPT-2 language model that generates dialogue inspired by Tony Stark (Iron Man) from the Marvel Cinematic Universe (MCU). This project demonstrates how GPT-2 can be fine-tuned on a custom dialogue dataset using Hugging Face Transformers and deployed with Streamlit.

> **Developed as Task 01 for the Prodigy Infotech Generative AI Virtual Internship.**

---

## 🚀 Features

- 🤖 Fine-tuned GPT-2 language model
- 💬 Tony Stark-inspired dialogue generation
- 🌐 Interactive Streamlit web application
- 🎛️ Adjustable text generation parameters
- 🧠 Built with Hugging Face Transformers
- ⚡ Powered by PyTorch
- 📊 Custom dataset training
- 📈 Beginner-friendly implementation

---

## 🖼️ Demo

### Streamlit Interface

> Add your application screenshot here.

```
screenshots/demo.png
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| PyTorch | Deep Learning Framework |
| Hugging Face Transformers | GPT-2 Fine-Tuning |
| Streamlit | Web Application |
| Datasets | Dataset Loading |
| Accelerate | Training Support |

---

## 📂 Project Structure

```text
PRODIGY_GA_01/
│
├── app.py
├── train.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── dataset.txt
│
├── screenshots/
│   └── demo.png
│
└── model/
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/sakkshhiii/PRODIGY_GA_01.git
cd PRODIGY_GA_01
```

### 2. Create a Virtual Environment

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🏋️ Train the Model

```bash
python train.py
```

The trained model will be saved automatically inside the **model/** directory.

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

Open your browser and visit:

```
http://localhost:8501
```

---

## 💬 Example Prompts

```text
Tony:
```

```text
Steve: We need a plan.
Tony:
```

```text
Pepper: Tony, are you listening?
Tony:
```

```text
Peter: Mr. Stark, I made a mistake.
Tony:
```

---

## 📁 Dataset

The model is trained on a custom dataset containing **original Tony Stark-inspired conversations**.

Example:

```text
Tony: I don't wait for opportunities. I build them.
Pepper: Are you working again?
Tony: Innovation doesn't believe in weekends.
```

---

## 📌 Model Files

Due to GitHub's file size limitations, the trained model is **not included** in this repository.

Generate the model locally using:

```bash
python train.py
```

---

## 📚 Learning Outcomes

- GPT-2 Fine-Tuning
- Transformer Architecture
- Tokenization
- Language Modeling
- Text Generation
- Hugging Face Transformers
- PyTorch Training
- Streamlit Deployment

---

## 🔮 Future Improvements

- Multi-turn conversations
- Better prompt engineering
- Memory-based responses
- RAG Integration
- Voice assistant support
- Larger language models
- Hugging Face Spaces deployment

---

## 🤝 Contributing

Contributions are welcome!

Feel free to fork the repository, improve the project, and submit a pull request.

---

## 📜 License

This project is intended for educational and research purposes only.

The dialogue dataset included in this repository consists of original Tony Stark-inspired content and is not affiliated with or endorsed by Marvel Studios.

---

## 👩‍💻 Author

**Sakshi Bhardwaj**

GitHub: https://github.com/sakkshhiii
