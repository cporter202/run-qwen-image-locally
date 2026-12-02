<p align="center">
  <img src="assets/hero.png" alt="Run Qwen Image 2.1 locally" width="100%">
</p>

<h1 align="center">Run Qwen Image 2.1 Locally</h1>

<p align="center">
  <a href="https://thechatr.ai/?fpr=chris-4d46ca"><img src="https://img.shields.io/badge/Try%20it%20hosted-Click%20here-7c3aed?style=for-the-badge" alt="Try it hosted"></a>
  <img src="https://img.shields.io/github/stars/cporter202/run-qwen-image-locally?style=flat-square" alt="GitHub stars">
  <img src="https://img.shields.io/github/forks/cporter202/run-qwen-image-locally?style=flat-square" alt="GitHub forks">
  <img src="https://img.shields.io/github/license/cporter202/run-qwen-image-locally?style=flat-square" alt="License">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square" alt="Python">
  <img src="https://img.shields.io/badge/ComfyUI-0.37%2B-111111?style=flat-square" alt="ComfyUI">
  <img src="https://img.shields.io/badge/Diffusers-QwenImage21-FF6F00?style=flat-square" alt="Diffusers">
</p>

<p align="center"><strong>Generate images with Qwen Image 2.1, on your own machine, or skip the setup and use it hosted in minutes.</strong></p>


Affiliate disclosure: this repo contains an affiliate link to Chatr AI. If you use that link and buy something, I may earn a commission at no extra cost to you.

## Try it now, no setup

Want to use Qwen Image 2.1 right now, with no GPU, no downloads, and no setup?

Try the hosted version here: [**Click here to try it hosted**](https://thechatr.ai/?fpr=chris-4d46ca)

That is the fastest way to use it. Click the link, sign up, and start generating.

## Hosted or local

|  | Hosted | Local |
|---|---|---|
| Setup time | Minutes, sign up and go | Hours, install, download, troubleshoot |
| GPU needed | No | Yes, your own GPU |
| Download | None | 4 to 14 GB for the transformer alone, plus text encoder and VAE |
| Cost to start | Pay for the hosted plan you choose | Free guide, but you pay for the hardware and time |

Most people should use the hosted link above. It skips all of the setup below.

Don't want to set up a GPU? Try the hosted version here: [Click here to try the hosted version](https://thechatr.ai/?fpr=chris-4d46ca)

## What this is

Qwen Image 2.1 is a 7B image generation and editing model from the Qwen team. It does text to image and image editing in the same model. It also supports transparent RGBA output and up to 10 reference images.

This repo is about one quantized build: chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized

That build is a rank 128 Omni adapter merged into Qwen/Qwen-Image-2.1 at LoRA strength 1.0, then quantized. It ships transformer weights only. The text encoder, processor and VAE are not included. You take those from the base repo Qwen/Qwen-Image-2.1.

If you just want to generate images, use the hosted link at the top. The local guide below is only for people who specifically want to run the model on their own machine.

<details>
<summary><strong>Run it locally, the full guide. Click to open.</strong></summary>

## Who the local guide is for

This is for you if you want to run the model locally, try different quantized builds, or use ComfyUI or Diffusers instead of a hosted service.

It is not a hosted service. You need your own GPU, disk space, and time to download the model files.

## What you need

Use the numbers below as a starting point. They come from ChatR Labs measurements on a single RTX 5090 with 32 GB, at 35 steps, er_sde, 768 x 1152.

Peak VRAM in that test was about 14 GB for BF16, about 8 GB for Q5_K_M, and about 4 GB for NVFP4.

ChatR Labs also notes that the BF16 pipeline does not fit comfortably beside a full text encoder on a 24 GB card. Use CPU offload there.

You also need disk space for the files you pick. The ChatR transformer files range from 3.67 GB for the NF4 Diffusers folder to 14.23 GB for BF16. The text encoder and VAE are extra, on top of that.

ComfyUI 0.37.0 or newer adds native Qwen Image 2.1 support. The ChatR BF16 ComfyUI workflow was verified with ComfyUI 0.39.0 and frontend 1.53.6.

Stuck already? Skip the setup and use the hosted version here: [Click here to skip the setup](https://thechatr.ai/?fpr=chris-4d46ca)

## Pick a build

Pick one transformer file. Do not download them all.

ChatR Labs recommends these starting points.

For ComfyUI with one file for both workflows, pick any GGUF build.

For Diffusers with the smallest download, pick NF4, which needs bitsandbytes.

For Diffusers with the best fidelity, pick FP8 torchao, which needs torchao.

For maximum fidelity overall, pick BF16 GGUF, BF16 safetensors, or Q8_0.

For Diffusers without the gguf package, use the BF16 folder with plain from_pretrained.

The files below are from the ChatR Labs page.

| File | Size | Runtime |
|---|---|---|
| qwen-image-2.1-step90000-BF16.gguf | 14.23 GB | ComfyUI, Diffusers |
| qwen-image-2.1-step90000-Q8_0.gguf | 7.69 GB | ComfyUI, Diffusers |
| qwen-image-2.1-step90000-Q6_K.gguf | 6.00 GB | ComfyUI, Diffusers |
| qwen-image-2.1-step90000-Q5_K_M.gguf | 5.21 GB | ComfyUI, Diffusers |
| qwen-image-2.1-step90000-Q4_K_M.gguf | 4.47 GB | ComfyUI, Diffusers |
| qwen-image-2.1-step90000-Q4_0.gguf | 4.20 GB | ComfyUI, Diffusers |
| qwen-image-2.1-step90000-FP8-comfy.safetensors | 7.12 GB | ComfyUI only |
| qwen-image-2.1-step90000-INT8-ConvRot-comfy.safetensors | 7.26 GB | ComfyUI only |
| qwen-image-2.1-step90000-NVFP4-comfy.safetensors | 4.20 GB | ComfyUI only |
| qwen-image-2.1-step90000-FP8-torchao/ | 7.12 GB | Diffusers only |
| qwen-image-2.1-step90000-NF4-bnb/ | 3.67 GB | Diffusers only |
| qwen-image-2.1-step90000-BF16/ | 14.23 GB | Diffusers, ComfyUI with the BF16 workflow |

Notes from ChatR Labs: NVFP4 in ComfyUI is clearly lower quality than the other builds. Use it only when memory is the main constraint. The Diffusers INT8 bitsandbytes build does not work for text to image in their tests. It produces black images or noise. Image editing works with it. For text to image in Diffusers, use FP8 torchao, NF4, a GGUF build, or the BF16 folder.

## Quick start with Diffusers

This is the Python path. It uses the script in this repo.

First install the dependencies from the Qwen Image 2.1 page.

```bash
pip install torch>=2.4.0
pip install transformers>=5.17
pip install git+https://github.com/huggingface/diffusers
pip install accelerate pillow
```

Then install the requirements for this repo.

```bash
pip install -r requirements.txt
```

Download one GGUF file from chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized. The example below uses Q5_K_M, which is 5.21 GB.

Put the file in the same folder as the script, or pass its path with the model file option.

Then run the script.

```bash
python scripts/run.py --prompt "A blue ceramic mug on a wooden table by a window, soft morning light, product photography" --output generated.png
```

The script loads the ChatR GGUF transformer with QwenImage21Transformer2DModel.from_single_file, then loads the rest of the pipeline from Qwen/Qwen-Image-2.1. That matches the ChatR Labs Diffusers example.

The defaults in the script are the ChatR Labs recommended settings for the standard model: 35 steps, true CFG scale 5.0, 1024 x 1024, and a single space as the negative prompt.

ChatR Labs notes that an omitted or empty negative prompt disables true CFG even when true_cfg_scale is greater than 1. Use a single space if you do not need a specific negative prompt.

The script also enables model CPU offload, as shown in the ChatR Labs GGUF example.

If you want the base Qwen model instead of the ChatR build, use the base only option in the script. That loads Qwen/Qwen-Image-2.1 directly with QwenImage21Pipeline.from_pretrained.

## ComfyUI path

Use ComfyUI 0.37.0 or newer for native Qwen Image 2.1 support.

For the ChatR GGUF builds, put one file here.

```text
ComfyUI/models/diffusion_models/qwen-image-2.1-step90000-Q5_K_M.gguf
```

Put the Qwen Image 2.1 text encoder in ComfyUI/models/text_encoders/ and the Qwen Image 2.1 VAE in ComfyUI/models/vae/.

For GGUF, use the Unet Loader GGUF node and pick the file. That works for both text to image and editing.

For Comfy native safetensors, use the Load Diffusion Model node and pick a file ending in -comfy.safetensors.

For editing, encode the reference image with Text Encoder Qwen Image in edit mode. The latent comes from that node.

Use these starting settings from ChatR Labs: sampler er_sde, scheduler simple, 35 steps, CFG 5.0, negative prompt as a single space, output resolution 768 x 1152 or 1024 x 1024, KV cache enabled.

For the BF16 workflow, ChatR Labs provides a workflow_example.json file on the model page. Download that file and drag it into ComfyUI. It was verified with ComfyUI 0.39.0 and frontend 1.53.6.

That BF16 workflow expects these three files at these paths.

```text
models/diffusion_models/chatrlabs_qwen_image21_step90000_bf16.safetensors
models/text_encoders/qwen3vl_8b_int8_convrot.safetensors
models/vae/qwen_image_2.1_vae_bf16.safetensors
```

Rename the downloaded BF16 transformer from diffusion_pytorch_model.safetensors to chatrlabs_qwen_image21_step90000_bf16.safetensors. The weights are unchanged.

This repo does not include its own ComfyUI workflow JSON. I did not want to ship a workflow file I had not verified node by node. Use the ChatR Labs workflow_example.json or the built in ComfyUI Qwen Image 2.1 templates instead.

## Turbo LoRA, optional

ChatR Labs also provides Turbo LoRA files for faster generation.

The 8 step Turbo LoRA generates in 8 steps with CFG 1.0, about 6 to 7 times faster than 35 steps with CFG 5.0 in their tests. The 4 step Turbo LoRA released on 2026-11-30 generates in 4 steps with CFG 1.0.

The Turbo LoRA file names are chatrlabs-omni-turbo-8step-fp32.safetensors and chatrlabs-omni-turbo-4step-fp32.safetensors.

In Diffusers, load the Turbo LoRA as an adapter with strength 1.0, not merged. In ComfyUI, put the file in ComfyUI/models/loras/ and add LoraLoaderModelOnly with strength 1.0 after the model loader.

This repo does not enable the Turbo LoRA by default. The script uses the standard 35 step settings unless you change the steps and CFG yourself.

## Example prompts

These are SFW examples only. They are adapted from the prompts published by Qwen and ChatR Labs.

Use them to test that your setup works before you try your own ideas.

* A blue ceramic mug on a wooden table by a window, soft morning light, product photography
* A neon shop sign that reads "QWEN IMAGE 2.1", rainy night, reflections on wet pavement
* This is an RGBA image with transparency. A cute cartoon dragon sticker. The image has alpha channel and the background is transparent.
* A cozy reading nook with a leather armchair, warm lamp light, books stacked on a side table, photorealistic interior photography
* A vintage bicycle leaning against a brick wall in a sunny European street, travel photography

For image editing, try a simple change first.

* Change the mug to green, keep everything else unchanged

## Troubleshooting

Start with the simplest case: Q5_K_M in Diffusers, 1024 x 1024, 35 steps, CFG 5.0.

If you get an out of memory error, try a smaller build such as Q4_K_M, a smaller output size such as 768 x 1152, or CPU offload. The script already enables CPU offload.

If your image is black or noise in Diffusers, check that you did not use the INT8 bitsandbytes build for text to image. ChatR Labs reports that build does not work for text to image. Use FP8 torchao, NF4, a GGUF build, or the BF16 folder instead.

If ComfyUI says it cannot find a model, check the folder names. The transformer goes in diffusion_models, the text encoder goes in text_encoders, and the VAE goes in vae.

If ComfyUI cannot load a GGUF file, check that you are using a ComfyUI GGUF loader that supports Qwen Image 2.1. The ChatR page notes that the BF16 ComfyUI workflow was verified with the native UNETLoader in ComfyUI 0.39.0. Support should not be assumed for older or different loaders.

If generation is slow, that is expected at 35 steps on a consumer card. The Turbo LoRA section above is the faster option published by ChatR Labs.

Keep VAE tiling off for this model. ChatR Labs notes that tiled decoding adds visible vertical colour streaks.

Still stuck? Skip the setup and use the hosted version here: [Click here to use the hosted version](https://thechatr.ai/?fpr=chris-4d46ca)

## What this repo does not do

This repo does not include model weights. You download those from Hugging Face.

This repo does not include a stable-diffusion.cpp guide. That path was not verified for this exact ChatR build.

This repo does not include explicit example prompts or images. Keep your own prompts and outputs within the rules of the service and model license you are using.

A note on a related file: AtomicChat/Qwen-Image-2.1-Turbo-Uncensored-GGUF is only the text encoder, not a complete model. It needs a separate denoiser and VAE via stable-diffusion.cpp. Do not present that GGUF file as a standalone image model.

Note: scripts/run.py follows the published ChatR Labs code, but it has only been syntax checked here, not run end to end on a GPU yet. Check the model file path and Diffusers version before running it.

</details>

## Try it hosted

Don't want to set up a GPU? Try the hosted version here: [Click here to try it hosted](https://thechatr.ai/?fpr=chris-4d46ca)

That is an affiliate link. If you use it and buy something, I may earn a commission at no extra cost to you.

Use the local guide above if you want to run the model yourself. Use the hosted link if you want to skip the download and setup.

## Sources

* Qwen/Qwen-Image-2.1 on Hugging Face: https://huggingface.co/Qwen/Qwen-Image-2.1
* chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized on Hugging Face: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized
* Diffusers QwenImage21 docs: https://huggingface.co/docs/diffusers/en/api/pipelines/qwenimage21
* ComfyUI Qwen Image 2.1 blog: https://blog.comfy.org/p/qwen-image-21-in-comfyui-open-weight

## License

The model weights in this guide are under the Qwen Research License Agreement. ChatR Labs states that use is limited to non-commercial research and evaluation unless separately licensed by the upstream rights holder.

This repo itself, the guide text and the script, is MIT licensed. See LICENSE.
