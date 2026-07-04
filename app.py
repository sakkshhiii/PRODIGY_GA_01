import streamlit as st
import torch
from transformers import GPT2LMHeadModel, GPT2Tokenizer

MODEL_PATH = "model"

st.set_page_config(
    page_title="Tony Stark GPT-2",
    page_icon="🤖",
    layout="centered"
)

device = "cuda" if torch.cuda.is_available() else "cpu"


@st.cache_resource
def load_model():
    tokenizer = GPT2Tokenizer.from_pretrained(MODEL_PATH)
    model = GPT2LMHeadModel.from_pretrained(MODEL_PATH)

    tokenizer.pad_token = tokenizer.eos_token
    model.config.pad_token_id = tokenizer.eos_token_id

    model.to(device)
    model.eval()

    return tokenizer, model


tokenizer, model = load_model()

st.title("🤖 Tony Stark GPT-2")
st.write("Generate Tony Stark style responses using a fine-tuned GPT-2 model.")

prompt = st.text_area(
    "Enter your prompt",
    value="Tony:"
)

max_new_tokens = st.slider(
    "Maximum New Tokens",
    20,
    200,
    80
)

temperature = st.slider(
    "Temperature",
    0.1,
    2.0,
    0.8
)

top_k = st.slider(
    "Top-K",
    10,
    100,
    50
)

top_p = st.slider(
    "Top-P",
    0.1,
    1.0,
    0.95
)

if st.button("Generate"):

    inputs = tokenizer(
        prompt,
        return_tensors="pt"
    ).to(device)

    with torch.no_grad():

        outputs = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            do_sample=True,
            temperature=temperature,
            top_k=top_k,
            top_p=top_p,
            repetition_penalty=1.2,
            no_repeat_ngram_size=2,
            pad_token_id=tokenizer.eos_token_id,
            eos_token_id=tokenizer.eos_token_id
        )

    text = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    )

    st.subheader("Generated Response")
    st.success(text)