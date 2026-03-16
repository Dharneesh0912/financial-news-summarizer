from transformers import T5Tokenizer, T5ForConditionalGeneration
import torch

# Initialize model and tokenizer outside the function to avoid reloading on every call
model_name = "t5-small"
tokenizer = T5Tokenizer.from_pretrained(model_name)
model = T5ForConditionalGeneration.from_pretrained(model_name)

def summarize_text(text):
    try:
        inputs = tokenizer.encode("summarize: " + text, return_tensors="pt", max_length=512, truncation=True)
        # Generate summary
        summary_ids = model.generate(
            inputs,
            max_new_tokens=50,
            min_length=10,
            length_penalty=2.0,
            num_beams=4,
            early_stopping=True
        )
        summary = tokenizer.decode(summary_ids[0], skip_special_tokens=True)
        return summary
    except Exception as e:
        return f"Error: {str(e)}"