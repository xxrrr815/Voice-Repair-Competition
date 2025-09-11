from demucs.pretrained import get_model
import torch


def main():
    print("Testting DEMUCE environment...")

    # 检查 GPU 是否可用
    device='cuda' if torch.cuda.is_available() else 'cpu'
    print(f"Using device: %s" % device)

    # 加载预训练模型
    print("Loading pretrained model...")
    model=get_model('htdemucs')

    print("Model loaded successfully!")
    print(f"Model structure: {model}")

if __name__ == "__main__":
    main()