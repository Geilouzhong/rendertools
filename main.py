from pixel_renderer import PixelRenderer, PixelFormat
import numpy as np
import cv2


def main():
    print("MCP Tool Project with Pixel Rendering API!")
    
    # Create a renderer instance
    renderer = PixelRenderer()
    
    # Example 1: Create and render a simple RGB image
    width, height = 200, 150
    
    # Create sample RGB data (red gradient)
    rgb_data = np.zeros((height, width, 3), dtype=np.uint8)
    rgb_data[:, :, 0] = np.linspace(0, 255, width, dtype=np.uint8)  # Red channel gradient
    rgb_data[:, :, 1] = 0  # Green channel
    rgb_data[:, :, 2] = 0  # Blue channel
    
    # Render RGB data
    rendered_rgb = renderer.render_rgb888(rgb_data.flatten(), width, height)
    
    # Save the rendered image
    renderer.save(rendered_rgb, "sample_rgb_output.png")
    renderer.display(rendered_rgb)
    print("Saved sample RGB image as sample_rgb_output.png")
    
    # Example 2: Create and render a grayscale image
    gray_data = np.linspace(0, 255, width*height, dtype=np.uint8)
    rendered_gray = renderer.render(gray_data, width, height, PixelFormat.GRAY)
    
    # Save the rendered grayscale image
    renderer.save(rendered_gray, "sample_gray_output.png")
    renderer.display(rendered_gray)
    print("Saved sample grayscale image as sample_gray_output.png")
    
    # Example 3: Create and render an HSV image
    hsv_data = np.zeros((height, width, 3), dtype=np.float32)
    hsv_data[:, :, 0] = np.linspace(0, 180, width, dtype=np.float32)  # Hue
    hsv_data[:, :, 1] = np.linspace(0, 1, height, dtype=np.float32)[:, np.newaxis]  # Saturation
    hsv_data[:, :, 2] = 1.0  # Value
    
    rendered_hsv = renderer.render(hsv_data.flatten(), width, height, PixelFormat.HSV)
    
    # Save the rendered HSV image
    renderer.save(rendered_hsv, "sample_hsv_output.png")
    renderer.display(rendered_hsv)
    print("Saved sample HSV image as sample_hsv_output.png")


if __name__ == "__main__":
    main()