"""
ComfyUI UNET Loader with Model Name

This custom node is based on the UNETLoader implementation from ComfyUI.
Loads a UNET model and outputs both the MODEL and the model name as a string.

Original ComfyUI project: https://github.com/comfyanonymous/ComfyUI
License: GPL-3.0

Copyright (C) 2024 UNET Loader with Name Contributors

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.
"""
from typing_extensions import override
import os
import torch

from comfy_api.latest import ComfyExtension, io
import folder_paths
import comfy.sd

print("[UNET Loader with Name] Loading...")
print("[UNET Loader with Name] Node: Load Diffusion Model (with Name)")


class UNETLoaderWithName(io.ComfyNode):
    """
    Load Diffusion Model (UNET) with Name

    Loads a UNET diffusion model and outputs both the MODEL and the model name as a string.
    This is useful for including the model name in filenames or metadata.
    """

    @classmethod
    def define_schema(cls) -> io.Schema:
        return io.Schema(
            node_id="UNETLoaderWithName",
            display_name="Load Diffusion Model (with Name)",
            category="loaders",
            inputs=[
                io.Combo.Input(
                    "unet_name",
                    options=folder_paths.get_filename_list("diffusion_models")
                ),
                io.Combo.Input(
                    "weight_dtype",
                    options=["default", "fp8_e4m3fn", "fp8_e4m3fn_fast", "fp8_e5m2"],
                    default="default"
                ),
            ],
            outputs=[
                io.Model.Output(),  # MODEL
                io.String.Output(),  # MODEL_NAME
            ],
        )

    @classmethod
    def execute(cls, unet_name: str, weight_dtype: str) -> io.NodeOutput:
        model_options = {}
        if weight_dtype == "fp8_e4m3fn":
            model_options["dtype"] = torch.float8_e4m3fn
        elif weight_dtype == "fp8_e4m3fn_fast":
            model_options["dtype"] = torch.float8_e4m3fn
            model_options["fp8_optimizations"] = True
        elif weight_dtype == "fp8_e5m2":
            model_options["dtype"] = torch.float8_e5m2

        unet_path = folder_paths.get_full_path_or_raise("diffusion_models", unet_name)
        model = comfy.sd.load_diffusion_model(unet_path, model_options=model_options)

        # Extract model name from filename (remove extension)
        model_name = os.path.splitext(unet_name)[0]

        return io.NodeOutput(model, model_name)


class UNETLoaderWithNameExtension(ComfyExtension):
    """Extension for UNET Loader with Name"""

    @override
    async def get_node_list(self) -> list[type[io.ComfyNode]]:
        return [
            UNETLoaderWithName,
        ]


async def comfy_entrypoint() -> UNETLoaderWithNameExtension:
    """ComfyUI entry point"""
    print("[UNET Loader with Name] Successfully loaded! ✓")
    return UNETLoaderWithNameExtension()
