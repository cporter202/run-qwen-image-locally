"""Run Qwen Image 2.1 locally with Diffusers.

Default path: load the ChatR Labs GGUF transformer from a local file,
then load the text encoder, processor, VAE and scheduler from the
base repo Qwen/Qwen-Image-2.1. This follows the example published on
chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized.

The GGUF file is transformer weights only. It is not a complete model
on its own. The base repo supplies the other components.

Use --base-only to skip the ChatR file and load Qwen/Qwen-Image-2.1
directly instead.

This script was syntax checked only. It was not run against a GPU
here. Check the model file path and the Diffusers version before
presenting a run as tested.
"""

import argparse

import torch
from diffusers import QwenImage21Pipeline, QwenImage21Transformer2DModel


def build_pipe(args):
    if args.base_only:
        pipe = QwenImage21Pipeline.from_pretrained(
            "Qwen/Qwen-Image-2.1", torch_dtype=torch.bfloat16
        )
    else:
        from diffusers import GGUFQuantizationConfig

        transformer = QwenImage21Transformer2DModel.from_single_file(
            args.model_file,
            quantization_config=GGUFQuantizationConfig(
                compute_dtype=torch.bfloat16
            ),
            config="Qwen/Qwen-Image-2.1",
            subfolder="transformer",
            torch_dtype=torch.bfloat16,
        )
        pipe = QwenImage21Pipeline.from_pretrained(
            "Qwen/Qwen-Image-2.1",
            transformer=transformer,
            torch_dtype=torch.bfloat16,
        )

    pipe.enable_model_cpu_offload()
    return pipe


def main():
    parser = argparse.ArgumentParser(
        description="Generate one image with Qwen Image 2.1 in Diffusers."
    )
    parser.add_argument("--prompt", required=True, help="Text prompt.")
    parser.add_argument(
        "--model-file",
        default="qwen-image-2.1-step90000-Q5_K_M.gguf",
        help="Local ChatR GGUF transformer file.",
    )
    parser.add_argument(
        "--base-only",
        action="store_true",
        help="Load Qwen/Qwen-Image-2.1 directly, without a ChatR file.",
    )
    parser.add_argument("--output", default="generated.png")
    parser.add_argument("--width", type=int, default=1024)
    parser.add_argument("--height", type=int, default=1024)
    parser.add_argument("--steps", type=int, default=35)
    parser.add_argument("--cfg", type=float, default=5.0)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument(
        "--negative-prompt",
        default=" ",
        help="Single space by default. An empty negative prompt disables true CFG.",
    )
    args = parser.parse_args()

    pipe = build_pipe(args)

    image = pipe(
        prompt=args.prompt,
        negative_prompt=args.negative_prompt,
        width=args.width,
        height=args.height,
        num_inference_steps=args.steps,
        true_cfg_scale=args.cfg,
        use_kv_cache=True,
        generator=torch.Generator("cuda").manual_seed(args.seed),
    ).images[0]

    image.save(args.output)
    print(f"Saved {args.output}")


if __name__ == "__main__":
    main()
