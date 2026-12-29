"""Fine-tune HuggingFaceTB/SmolLM2-135M-Instruct with LoRA on smriti_dataset.jsonl and merge weights."""

from pathlib import Path
import torch
from datasets import load_dataset
from peft import LoraConfig, get_peft_model
from transformers import AutoModelForCausalLM, AutoTokenizer
from trl import SFTConfig, SFTTrainer

BASE_MODEL = "HuggingFaceTB/SmolLM2-135M-Instruct"
TRAINING_DIR = Path(__file__).parent
DATASET_PATH = TRAINING_DIR / "smriti_dataset.jsonl"
OUTPUT_HF_DIR = TRAINING_DIR / "smriti-1-hf"


def main() -> None:
    print(f"Loading tokenizer and base model: {BASE_MODEL}")
    tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token

    dtype = torch.float16 if torch.cuda.is_available() else torch.float32
    model = AutoModelForCausalLM.from_pretrained(BASE_MODEL, torch_dtype=dtype)

    lora_config = LoraConfig(
        r=16,
        lora_alpha=32,
        lora_dropout=0.05,
        bias="none",
        task_type="CAUSAL_LM",
        target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"],
    )
    model = get_peft_model(model, lora_config)
    model.print_trainable_parameters()

    dataset = load_dataset("json", data_files=str(DATASET_PATH), split="train")

    def format_chat(example):
        text = tokenizer.apply_chat_template(
            example["messages"],
            tokenize=False,
            add_generation_prompt=False,
        )
        return {"text": text}

    dataset = dataset.map(format_chat, remove_columns=dataset.column_names)

    sft_config = SFTConfig(
        output_dir=str(TRAINING_DIR / "checkpoints"),
        num_train_epochs=3,
        per_device_train_batch_size=4,
        gradient_accumulation_steps=2,
        learning_rate=2e-4,
        lr_scheduler_type="cosine",
        warmup_steps=5,
        logging_steps=10,
        save_strategy="no",
        bf16=False,
        fp16=torch.cuda.is_available(),
        max_length=512,
        dataset_text_field="text",
        report_to="none",
    )

    trainer = SFTTrainer(
        model=model,
        args=sft_config,
        train_dataset=dataset,
        processing_class=tokenizer,
    )

    print("Starting fine-tuning...")
    trainer.train()

    print(f"Merging LoRA weights and saving to {OUTPUT_HF_DIR}...")
    merged_model = model.merge_and_unload()
    OUTPUT_HF_DIR.mkdir(parents=True, exist_ok=True)
    merged_model.save_pretrained(OUTPUT_HF_DIR, safe_serialization=True)
    tokenizer.save_pretrained(OUTPUT_HF_DIR)
    print("Done saving merged Hugging Face model.")


if __name__ == "__main__":
    main()
