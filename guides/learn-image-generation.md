### Learn about image generation

Text-to-image models learn relationships between pictures and their
descriptions during training. When you enter a prompt, the trained
model uses what it learned to generate an image that matches your
description. Many image generators use a process called diffusion,
which gradually turns random noise into an image guided by your prompt.

ComfyUI lets you connect visual blocks called nodes to build an
image-generation workflow. For example, one node loads the model,
another processes your prompt, and another saves the finished image.

Try generating “a watercolor painting of a mountain at sunrise.”
Then change only “watercolor” to “pencil sketch” and other settings 
fixed. Compare how the change affects the result.

[ComfyUI tutorial: Generate your first image](https://docs.comfy.org/get_started/first_generation)