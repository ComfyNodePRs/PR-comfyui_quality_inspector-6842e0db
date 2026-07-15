import torch

class ImageQualityInspector:
    def __init__(self):
        pass
        
    @classmethod
    def INPUT_TYPES(cls):
        """Defines the input parameters for the ComfyUI node interface."""
        return {
            "required": {
                "image": ("IMAGE",),
                "min_width": ("INT", {"default": 1024, "min": 64, "max": 8192, "step": 64}),
                "min_height": ("INT", {"default": 1024, "min": 64, "max": 8192, "step": 64}),
            },
        }

    RETURN_TYPES = ("IMAGE", "STRING")
    RETURN_NAMES = ("PASSED_IMAGE", "INSPECTION_LOG")
    FUNCTION = "inspect_and_route"
    CATEGORY = "InspectionTools"

    def inspect_and_route(self, image, min_width, min_height):
        """
        Inspects the incoming PyTorch image tensor.
        ComfyUI images arrive as a 4D batch tensor: [B, H, W, C]
        """
        # Extract dimensions from the PyTorch tensor
        batch_size, height, width, channels = image.shape
        
        # Perform validation checks
        width_passed = width >= min_width
        height_passed = height >= min_height
        
        if width_passed and height_passed:
            status = f"✅ INSPECTION PASSED: Image dimensions ({width}x{height}) meet or exceed target threshold ({min_width}x{min_height})."
            # Pass the original tensor forward
            output_image = image
        else:
            status = f"❌ INSPECTION FAILED: Dimensions ({width}x{height}) are below required threshold ({min_width}x{min_height})."
            # Return an empty/black tensor to halt down-stream quality degradation
            output_image = torch.zeros((1, 64, 64, 3), dtype=image.dtype, device=image.device)

        print(f"[Nuclear-Grade AI Quality Gate] {status}")
        return (output_image, status)

# Node registration mapping for ComfyUI backend
NODE_CLASS_MAPPINGS = {
    "ImageQualityInspector": ImageQualityInspector
}

# Human-readable display names for the ComfyUI frontend menu
NODE_DISPLAY_NAME_MAPPINGS = {
    "ImageQualityInspector": "☢️ Quality Assurance Inspector"
}
