"""
Pixel Renderer API for various pixel formats using OpenCV
"""
import cv2
import numpy as np
from typing import Union, Tuple, List, Optional
from enum import Enum


class PixelFormat(Enum):
    """
    Supported pixel formats
    """
    # Grayscale formats
    GRAY = "GRAY"
    GRAY8 = "GRAY8"  # 8-bit grayscale
    GRAY16 = "GRAY16"  # 16-bit grayscale
    GRAYA = "GRAYA"  # Grayscale with alpha
    GRAYA88 = "GRAYA88"  # Grayscale with alpha (8 bits each)
    GRAYA1616 = "GRAYA1616"  # Grayscale with alpha (16 bits each)
    
    # RGB formats
    RGB = "RGB"
    RGB888 = "RGB888"  # 24-bit RGB
    RGB565 = "RGB565"  # 16-bit RGB (5 bits R, 6 bits G, 5 bits B)
    RGB555 = "RGB555"  # 15-bit RGB (5 bits R, 5 bits G, 5 bits B)
    RGB444 = "RGB444"  # 12-bit RGB (4 bits each)
    RGB101010 = "RGB101010"  # 30-bit RGB (10 bits each)
    
    # BGR formats
    BGR = "BGR"
    BGR888 = "BGR888"  # 24-bit BGR
    BGR565 = "BGR565"  # 16-bit BGR (5 bits B, 6 bits G, 5 bits R)
    BGR555 = "BGR555"  # 15-bit BGR (5 bits B, 5 bits G, 5 bits R)
    
    # RGBA formats
    RGBA = "RGBA"
    RGBA8888 = "RGBA8888"  # 32-bit RGBA (8 bits each)
    RGBA5551 = "RGBA5551"  # 16-bit RGBA (5 bits R, 5 bits G, 5 bits B, 1 bit A)
    RGBA4444 = "RGBA4444"  # 16-bit RGBA (4 bits each)
    RGBA1010102 = "RGBA1010102"  # 32-bit RGBA (10 bits each for RGB, 2 bits for A)
    
    # BGRA formats
    BGRA = "BGRA"
    BGRA8888 = "BGRA8888"  # 32-bit BGRA (8 bits each)
    BGRA5551 = "BGRA5551"  # 16-bit BGRA (5 bits B, 5 bits G, 5 bits R, 1 bit A)
    BGRA4444 = "BGRA4444"  # 16-bit BGRA (4 bits each)
    
    # Other formats
    HSV = "HSV"
    YUV = "YUV"
    YUV_NV12 = "YUV_NV12"
    YUV_NV21 = "YUV_NV21"
    YUV_I420 = "YUV_I420"
    YUV_YV12 = "YUV_YV12"


class PixelRenderer:
    """
    A class to render various pixel formats using OpenCV
    """

    def __init__(self):
        """
        Initialize the PixelRenderer
        """
        pass

    def render_gray(self, data: np.ndarray, width: int, height: int) -> np.ndarray:
        """
        Render grayscale image data
        
        Args:
            data: 1D or 2D array of grayscale pixel values
            width: Image width
            height: Image height
            
        Returns:
            Rendered BGR image (OpenCV format)
        """
        # Reshape data if it's 1D
        if len(data.shape) == 1:
            if data.size != width * height:
                raise ValueError("Data size doesn't match width * height")
            image = data.reshape((height, width))
        else:
            image = data
            
        # Convert to 8-bit if needed
        if image.dtype != np.uint8:
            image = cv2.normalize(image, None, 0, 255, cv2.NORM_MINMAX, dtype=cv2.CV_8U)
            
        # Convert grayscale to BGR for display
        return cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)

    def render_graya(self, data: np.ndarray, width: int, height: int) -> np.ndarray:
        """
        Render grayscale with alpha image data
        
        Args:
            data: 1D or 3D array of grayscale with alpha pixel values
            width: Image width
            height: Image height
            
        Returns:
            Rendered BGR image (OpenCV format)
        """
        # Reshape data if it's 1D
        if len(data.shape) == 1:
            if data.size != width * height * 2:
                raise ValueError("Data size doesn't match width * height * 2")
            image = data.reshape((height, width, 2))
        else:
            image = data
            
        # Extract grayscale and alpha channels
        gray_channel = image[:, :, 0]
        alpha_channel = image[:, :, 1]
        
        # Convert to 8-bit if needed
        if gray_channel.dtype != np.uint8:
            gray_channel = cv2.normalize(gray_channel, None, 0, 255, cv2.NORM_MINMAX, dtype=cv2.CV_8U)
            
        if alpha_channel.dtype != np.uint8:
            alpha_channel = cv2.normalize(alpha_channel, None, 0, 255, cv2.NORM_MINMAX, dtype=cv2.CV_8U)
        
        # Convert grayscale to BGR
        bgr_image = cv2.cvtColor(gray_channel, cv2.COLOR_GRAY2BGR)
        
        # Apply alpha blending with a white background
        # Create white background
        white_bg = np.ones_like(bgr_image, dtype=np.uint8) * 255
        
        # Normalize alpha channel to 0-1 range
        alpha_normalized = alpha_channel.astype(np.float32) / 255.0
        
        # Expand alpha to 3 channels
        alpha_expanded = np.stack([alpha_normalized, alpha_normalized, alpha_normalized], axis=2)
        
        # Blend image with white background based on alpha
        blended = (bgr_image * alpha_expanded + white_bg * (1 - alpha_expanded)).astype(np.uint8)
        
        return blended

    def render_graya88(self, data: np.ndarray, width: int, height: int) -> np.ndarray:
        """
        Render grayscale with alpha image data (8 bits each)
        
        Args:
            data: 1D or 3D array of grayscale with alpha pixel values (8 bits each)
            width: Image width
            height: Image height
            
        Returns:
            Rendered BGR image (OpenCV format)
        """
        return self.render_graya(data, width, height)

    def render_graya1616(self, data: np.ndarray, width: int, height: int) -> np.ndarray:
        """
        Render grayscale with alpha image data (16 bits each)
        
        Args:
            data: 1D or 3D array of grayscale with alpha pixel values (16 bits each)
            width: Image width
            height: Image height
            
        Returns:
            Rendered BGR image (OpenCV format)
        """
        # Reshape data if it's 1D
        if len(data.shape) == 1:
            if data.size != width * height * 2:
                raise ValueError("Data size doesn't match width * height * 2")
            image = data.reshape((height, width, 2))
        else:
            image = data
            
        # Extract grayscale and alpha channels
        gray_channel = image[:, :, 0]
        alpha_channel = image[:, :, 1]
        
        # Convert to 8-bit 
        if gray_channel.dtype != np.uint8:
            gray_channel = cv2.normalize(gray_channel, None, 0, 255, cv2.NORM_MINMAX, dtype=cv2.CV_8U)
            
        if alpha_channel.dtype != np.uint8:
            alpha_channel = cv2.normalize(alpha_channel, None, 0, 255, cv2.NORM_MINMAX, dtype=cv2.CV_8U)
        
        # Convert grayscale to BGR
        bgr_image = cv2.cvtColor(gray_channel, cv2.COLOR_GRAY2BGR)
        
        # Apply alpha blending with a white background
        # Create white background
        white_bg = np.ones_like(bgr_image, dtype=np.uint8) * 255
        
        # Normalize alpha channel to 0-1 range
        alpha_normalized = alpha_channel.astype(np.float32) / 255.0
        
        # Expand alpha to 3 channels
        alpha_expanded = np.stack([alpha_normalized, alpha_normalized, alpha_normalized], axis=2)
        
        # Blend image with white background based on alpha
        blended = (bgr_image * alpha_expanded + white_bg * (1 - alpha_expanded)).astype(np.uint8)
        
        return blended

    def render_rgb888(self, data: np.ndarray, width: int, height: int) -> np.ndarray:
        """
        Render RGB888 image data (24-bit RGB)
        
        Args:
            data: 1D or 3D array of RGB pixel values
            width: Image width
            height: Image height
            
        Returns:
            Rendered BGR image (OpenCV format)
        """
        # Reshape data if it's 1D
        if len(data.shape) == 1:
            if data.size != width * height * 3:
                raise ValueError("Data size doesn't match width * height * 3")
            image = data.reshape((height, width, 3))
        else:
            image = data
            
        # Convert to 8-bit if needed
        if image.dtype != np.uint8:
            image = cv2.normalize(image, None, 0, 255, cv2.NORM_MINMAX, dtype=cv2.CV_8U)
            
        # Convert RGB to BGR for display
        return cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

    def render_rgb565(self, data: np.ndarray, width: int, height: int) -> np.ndarray:
        """
        Render RGB565 image data (16-bit RGB: 5 bits R, 6 bits G, 5 bits B)
        
        Args:
            data: 1D array of RGB565 pixel values (16-bit values)
            width: Image width
            height: Image height
            
        Returns:
            Rendered BGR image (OpenCV format)
        """
        if len(data.shape) == 1:
            if data.size != width * height:
                raise ValueError("Data size doesn't match width * height")
            image = data.reshape((height, width))
        else:
            image = data
            
        # Convert RGB565 to RGB888
        if image.dtype != np.uint16:
            image = image.astype(np.uint16)
            
        # Extract components
        r = ((image & 0xF800) >> 11) * 255 // 31  # 5 bits to 8 bits
        g = ((image & 0x07E0) >> 5) * 255 // 63   # 6 bits to 8 bits
        b = (image & 0x001F) * 255 // 31          # 5 bits to 8 bits
        
        # Stack components
        rgb_image = np.dstack((r, g, b)).astype(np.uint8)
        
        # Convert RGB to BGR for display
        return cv2.cvtColor(rgb_image, cv2.COLOR_RGB2BGR)

    def render_rgb555(self, data: np.ndarray, width: int, height: int) -> np.ndarray:
        """
        Render RGB555 image data (15-bit RGB: 5 bits R, 5 bits G, 5 bits B)
        
        Args:
            data: 1D array of RGB555 pixel values (16-bit values, 1 bit ignored)
            width: Image width
            height: Image height
            
        Returns:
            Rendered BGR image (OpenCV format)
        """
        if len(data.shape) == 1:
            if data.size != width * height:
                raise ValueError("Data size doesn't match width * height")
            image = data.reshape((height, width))
        else:
            image = data
            
        # Convert RGB555 to RGB888
        if image.dtype != np.uint16:
            image = image.astype(np.uint16)
            
        # Extract components (ignore the highest bit)
        r = ((image & 0x7C00) >> 10) * 255 // 31  # 5 bits to 8 bits
        g = ((image & 0x03E0) >> 5) * 255 // 31   # 5 bits to 8 bits
        b = (image & 0x001F) * 255 // 31          # 5 bits to 8 bits
        
        # Stack components
        rgb_image = np.dstack((r, g, b)).astype(np.uint8)
        
        # Convert RGB to BGR for display
        return cv2.cvtColor(rgb_image, cv2.COLOR_RGB2BGR)

    def render_bgr888(self, data: np.ndarray, width: int, height: int) -> np.ndarray:
        """
        Render BGR888 image data (24-bit BGR, native OpenCV format)
        
        Args:
            data: 1D or 3D array of BGR pixel values
            width: Image width
            height: Image height
            
        Returns:
            Rendered BGR image (OpenCV format)
        """
        # Reshape data if it's 1D
        if len(data.shape) == 1:
            if data.size != width * height * 3:
                raise ValueError("Data size doesn't match width * height * 3")
            image = data.reshape((height, width, 3))
        else:
            image = data
            
        # Convert to 8-bit if needed
        if image.dtype != np.uint8:
            image = cv2.normalize(image, None, 0, 255, cv2.NORM_MINMAX, dtype=cv2.CV_8U)
            
        return image

    def render_bgr565(self, data: np.ndarray, width: int, height: int) -> np.ndarray:
        """
        Render BGR565 image data (16-bit BGR: 5 bits B, 6 bits G, 5 bits R)
        
        Args:
            data: 1D array of BGR565 pixel values (16-bit values)
            width: Image width
            height: Image height
            
        Returns:
            Rendered BGR image (OpenCV format)
        """
        if len(data.shape) == 1:
            if data.size != width * height:
                raise ValueError("Data size doesn't match width * height")
            image = data.reshape((height, width))
        else:
            image = data
            
        # Convert BGR565 to BGR888
        if image.dtype != np.uint16:
            image = image.astype(np.uint16)
            
        # Extract components
        b = ((image & 0xF800) >> 11) * 255 // 31  # 5 bits to 8 bits
        g = ((image & 0x07E0) >> 5) * 255 // 63   # 6 bits to 8 bits
        r = (image & 0x001F) * 255 // 31          # 5 bits to 8 bits
        
        # Stack components
        bgr_image = np.dstack((b, g, r)).astype(np.uint8)
        
        return bgr_image

    def render_bgr555(self, data: np.ndarray, width: int, height: int) -> np.ndarray:
        """
        Render BGR555 image data (15-bit BGR: 5 bits B, 5 bits G, 5 bits R)
        
        Args:
            data: 1D array of BGR555 pixel values (16-bit values, 1 bit ignored)
            width: Image width
            height: Image height
            
        Returns:
            Rendered BGR image (OpenCV format)
        """
        if len(data.shape) == 1:
            if data.size != width * height:
                raise ValueError("Data size doesn't match width * height")
            image = data.reshape((height, width))
        else:
            image = data
            
        # Convert BGR555 to BGR888
        if image.dtype != np.uint16:
            image = image.astype(np.uint16)
            
        # Extract components (ignore the highest bit)
        b = ((image & 0x7C00) >> 10) * 255 // 31  # 5 bits to 8 bits
        g = ((image & 0x03E0) >> 5) * 255 // 31   # 5 bits to 8 bits
        r = (image & 0x001F) * 255 // 31          # 5 bits to 8 bits
        
        # Stack components
        bgr_image = np.dstack((b, g, r)).astype(np.uint8)
        
        return bgr_image

    def render_rgba8888(self, data: np.ndarray, width: int, height: int) -> np.ndarray:
        """
        Render RGBA8888 image data (32-bit RGBA: 8 bits each)
        
        Args:
            data: 1D or 3D array of RGBA pixel values
            width: Image width
            height: Image height
            
        Returns:
            Rendered BGR image (OpenCV format)
        """
        # Reshape data if it's 1D
        if len(data.shape) == 1:
            if data.size != width * height * 4:
                raise ValueError("Data size doesn't match width * height * 4")
            image = data.reshape((height, width, 4))
        else:
            image = data
            
        # Convert to 8-bit if needed
        if image.dtype != np.uint8:
            image = cv2.normalize(image, None, 0, 255, cv2.NORM_MINMAX, dtype=cv2.CV_8U)
            
        # Convert RGBA to BGR for display (discarding alpha channel)
        return cv2.cvtColor(image, cv2.COLOR_RGBA2BGR)

    def render_rgba5551(self, data: np.ndarray, width: int, height: int) -> np.ndarray:
        """
        Render RGBA5551 image data (16-bit RGBA: 5 bits R, 5 bits G, 5 bits B, 1 bit A)
        
        Args:
            data: 1D array of RGBA5551 pixel values (16-bit values)
            width: Image width
            height: Image height
            
        Returns:
            Rendered BGR image (OpenCV format)
        """
        if len(data.shape) == 1:
            if data.size != width * height:
                raise ValueError("Data size doesn't match width * height")
            image = data.reshape((height, width))
        else:
            image = data
            
        # Convert RGBA5551 to RGBA8888
        if image.dtype != np.uint16:
            image = image.astype(np.uint16)
            
        # Extract components
        r = ((image & 0xF800) >> 11) * 255 // 31  # 5 bits to 8 bits
        g = ((image & 0x07C0) >> 6) * 255 // 31   # 5 bits to 8 bits
        b = ((image & 0x003E) >> 1) * 255 // 31   # 5 bits to 8 bits
        a = (image & 0x0001) * 255                # 1 bit to 8 bits
        
        # Stack components
        rgba_image = np.dstack((r, g, b, a)).astype(np.uint8)
        
        # Convert RGBA to BGR for display (discarding alpha channel)
        return cv2.cvtColor(rgba_image, cv2.COLOR_RGBA2BGR)

    def render_bgra8888(self, data: np.ndarray, width: int, height: int) -> np.ndarray:
        """
        Render BGRA8888 image data (32-bit BGRA: 8 bits each)
        
        Args:
            data: 1D or 3D array of BGRA pixel values
            width: Image width
            height: Image height
            
        Returns:
            Rendered BGR image (OpenCV format)
        """
        # Reshape data if it's 1D
        if len(data.shape) == 1:
            if data.size != width * height * 4:
                raise ValueError("Data size doesn't match width * height * 4")
            image = data.reshape((height, width, 4))
        else:
            image = data
            
        # Convert to 8-bit if needed
        if image.dtype != np.uint8:
            image = cv2.normalize(image, None, 0, 255, cv2.NORM_MINMAX, dtype=cv2.CV_8U)
            
        # Convert BGRA to BGR for display (discarding alpha channel)
        return cv2.cvtColor(image, cv2.COLOR_BGRA2BGR)

    def render_bgra5551(self, data: np.ndarray, width: int, height: int) -> np.ndarray:
        """
        Render BGRA5551 image data (16-bit BGRA: 5 bits B, 5 bits G, 5 bits R, 1 bit A)
        
        Args:
            data: 1D array of BGRA5551 pixel values (16-bit values)
            width: Image width
            height: Image height
            
        Returns:
            Rendered BGR image (OpenCV format)
        """
        if len(data.shape) == 1:
            if data.size != width * height:
                raise ValueError("Data size doesn't match width * height")
            image = data.reshape((height, width))
        else:
            image = data
            
        # Convert BGRA5551 to BGRA8888
        if image.dtype != np.uint16:
            image = image.astype(np.uint16)
            
        # Extract components
        b = ((image & 0xF800) >> 11) * 255 // 31  # 5 bits to 8 bits
        g = ((image & 0x07C0) >> 6) * 255 // 31   # 5 bits to 8 bits
        r = ((image & 0x003E) >> 1) * 255 // 31   # 5 bits to 8 bits
        a = (image & 0x0001) * 255                # 1 bit to 8 bits
        
        # Stack components
        bgra_image = np.dstack((b, g, r, a)).astype(np.uint8)
        
        # Convert BGRA to BGR for display (discarding alpha channel)
        return cv2.cvtColor(bgra_image, cv2.COLOR_BGRA2BGR)

    def render_hsv(self, data: np.ndarray, width: int, height: int) -> np.ndarray:
        """
        Render HSV image data
        
        Args:
            data: 1D or 3D array of HSV pixel values
            width: Image width
            height: Image height
            
        Returns:
            Rendered BGR image (OpenCV format)
        """
        # Reshape data if it's 1D
        if len(data.shape) == 1:
            if data.size != width * height * 3:
                raise ValueError("Data size doesn't match width * height * 3")
            image = data.reshape((height, width, 3))
        else:
            image = data
            
        # Normalize if needed (H: 0-180, S: 0-255, V: 0-255)
        if image.dtype != np.uint8:
            # Assuming float input (H: 0-1, S: 0-1, V: 0-1)
            image[:, :, 0] = cv2.normalize(image[:, :, 0], None, 0, 180, cv2.NORM_MINMAX, dtype=cv2.CV_8U)
            image[:, :, 1] = cv2.normalize(image[:, :, 1], None, 0, 255, cv2.NORM_MINMAX, dtype=cv2.CV_8U)
            image[:, :, 2] = cv2.normalize(image[:, :, 2], None, 0, 255, cv2.NORM_MINMAX, dtype=cv2.CV_8U)
            
        # Convert HSV to BGR for display
        return cv2.cvtColor(image, cv2.COLOR_HSV2BGR)

    def render_yuv_nv12(self, data: np.ndarray, width: int, height: int) -> np.ndarray:
        """
        Render YUV NV12 format data
        NV12 format: Y plane (width x height) + interleaved UV plane (width x height/2)
        
        Args:
            data: 1D array of YUV NV12 pixel values
            width: Image width (must be even)
            height: Image height (must be even)
            
        Returns:
            Rendered BGR image (OpenCV format)
        """
        if width % 2 != 0 or height % 2 != 0:
            raise ValueError("Width and height must be even for NV12 format")
            
        y_size = width * height
        uv_size = width * height // 2
        
        if data.size != y_size + uv_size:
            raise ValueError("Data size doesn't match NV12 format")
            
        # Extract Y and UV planes
        y_plane = data[:y_size].reshape((height, width))
        uv_plane = data[y_size:].reshape((height//2, width//2, 2))
        
        # Upsample UV plane to full resolution
        uv_plane_upsampled = cv2.resize(uv_plane, (width, height), interpolation=cv2.INTER_LINEAR)
        
        # Merge Y and UV planes
        yuv_image = np.dstack((y_plane, uv_plane_upsampled[:, :, 0], uv_plane_upsampled[:, :, 1]))
        
        # Convert to 8-bit if needed
        if yuv_image.dtype != np.uint8:
            yuv_image = cv2.normalize(yuv_image, None, 0, 255, cv2.NORM_MINMAX, dtype=cv2.CV_8U)
            
        # Convert YUV to BGR for display
        return cv2.cvtColor(yuv_image, cv2.COLOR_YUV2BGR)

    def render_yuv_nv21(self, data: np.ndarray, width: int, height: int) -> np.ndarray:
        """
        Render YUV NV21 format data
        NV21 format: Y plane (width x height) + interleaved VU plane (width x height/2)
        
        Args:
            data: 1D array of YUV NV21 pixel values
            width: Image width (must be even)
            height: Image height (must be even)
            
        Returns:
            Rendered BGR image (OpenCV format)
        """
        if width % 2 != 0 or height % 2 != 0:
            raise ValueError("Width and height must be even for NV21 format")
            
        y_size = width * height
        vu_size = width * height // 2
        
        if data.size != y_size + vu_size:
            raise ValueError("Data size doesn't match NV21 format")
            
        # Extract Y and VU planes
        y_plane = data[:y_size].reshape((height, width))
        vu_plane = data[y_size:].reshape((height//2, width//2, 2))
        
        # Reorder VU to UV
        uv_plane = vu_plane[:, :, [1, 0]]
        
        # Upsample UV plane to full resolution
        uv_plane_upsampled = cv2.resize(uv_plane, (width, height), interpolation=cv2.INTER_LINEAR)
        
        # Merge Y and UV planes
        yuv_image = np.dstack((y_plane, uv_plane_upsampled[:, :, 0], uv_plane_upsampled[:, :, 1]))
        
        # Convert to 8-bit if needed
        if yuv_image.dtype != np.uint8:
            yuv_image = cv2.normalize(yuv_image, None, 0, 255, cv2.NORM_MINMAX, dtype=cv2.CV_8U)
            
        # Convert YUV to BGR for display
        return cv2.cvtColor(yuv_image, cv2.COLOR_YUV2BGR)

    def render_yuv_i420(self, data: np.ndarray, width: int, height: int) -> np.ndarray:
        """
        Render YUV I420 format data
        I420 format: Y plane (width x height) + U plane (width/2 x height/2) + V plane (width/2 x height/2)
        
        Args:
            data: 1D array of YUV I420 pixel values
            width: Image width (must be even)
            height: Image height (must be even)
            
        Returns:
            Rendered BGR image (OpenCV format)
        """
        if width % 2 != 0 or height % 2 != 0:
            raise ValueError("Width and height must be even for I420 format")
            
        y_size = width * height
        u_size = width * height // 4
        v_size = width * height // 4
        
        if data.size != y_size + u_size + v_size:
            raise ValueError("Data size doesn't match I420 format")
            
        # Extract Y, U and V planes
        y_plane = data[:y_size].reshape((height, width))
        u_plane = data[y_size:y_size+u_size].reshape((height//2, width//2))
        v_plane = data[y_size+u_size:].reshape((height//2, width//2))
        
        # Upsample U and V planes to full resolution
        u_plane_upsampled = cv2.resize(u_plane, (width, height), interpolation=cv2.INTER_LINEAR)
        v_plane_upsampled = cv2.resize(v_plane, (width, height), interpolation=cv2.INTER_LINEAR)
        
        # Merge Y, U and V planes
        yuv_image = np.dstack((y_plane, u_plane_upsampled, v_plane_upsampled))
        
        # Convert to 8-bit if needed
        if yuv_image.dtype != np.uint8:
            yuv_image = cv2.normalize(yuv_image, None, 0, 255, cv2.NORM_MINMAX, dtype=cv2.CV_8U)
            
        # Convert YUV to BGR for display
        return cv2.cvtColor(yuv_image, cv2.COLOR_YUV2BGR)

    def render_yuv_yv12(self, data: np.ndarray, width: int, height: int) -> np.ndarray:
        """
        Render YUV YV12 format data
        YV12 format: Y plane (width x height) + V plane (width/2 x height/2) + U plane (width/2 x height/2)
        
        Args:
            data: 1D array of YUV YV12 pixel values
            width: Image width (must be even)
            height: Image height (must be even)
            
        Returns:
            Rendered BGR image (OpenCV format)
        """
        if width % 2 != 0 or height % 2 != 0:
            raise ValueError("Width and height must be even for YV12 format")
            
        y_size = width * height
        v_size = width * height // 4
        u_size = width * height // 4
        
        if data.size != y_size + v_size + u_size:
            raise ValueError("Data size doesn't match YV12 format")
            
        # Extract Y, V and U planes
        y_plane = data[:y_size].reshape((height, width))
        v_plane = data[y_size:y_size+v_size].reshape((height//2, width//2))
        u_plane = data[y_size+v_size:].reshape((height//2, width//2))
        
        # Upsample U and V planes to full resolution
        u_plane_upsampled = cv2.resize(u_plane, (width, height), interpolation=cv2.INTER_LINEAR)
        v_plane_upsampled = cv2.resize(v_plane, (width, height), interpolation=cv2.INTER_LINEAR)
        
        # Merge Y, U and V planes
        yuv_image = np.dstack((y_plane, u_plane_upsampled, v_plane_upsampled))
        
        # Convert to 8-bit if needed
        if yuv_image.dtype != np.uint8:
            yuv_image = cv2.normalize(yuv_image, None, 0, 255, cv2.NORM_MINMAX, dtype=cv2.CV_8U)
            
        # Convert YUV to BGR for display
        return cv2.cvtColor(yuv_image, cv2.COLOR_YUV2BGR)

    def render(self, data: np.ndarray, width: int, height: int, 
               pixel_format: PixelFormat) -> np.ndarray:
        """
        Generic render function for various pixel formats
        
        Args:
            data: Array of pixel values
            width: Image width
            height: Image height
            pixel_format: Format of the pixel data
            
        Returns:
            Rendered BGR image (OpenCV format)
        """
        if pixel_format in [PixelFormat.GRAY, PixelFormat.GRAY8, PixelFormat.GRAY16]:
            return self.render_gray(data, width, height)
        elif pixel_format in [PixelFormat.GRAYA, PixelFormat.GRAYA88]:
            return self.render_graya(data, width, height)
        elif pixel_format == PixelFormat.GRAYA1616:
            return self.render_graya1616(data, width, height)
        elif pixel_format in [PixelFormat.RGB, PixelFormat.RGB888]:
            return self.render_rgb888(data, width, height)
        elif pixel_format == PixelFormat.RGB565:
            return self.render_rgb565(data, width, height)
        elif pixel_format == PixelFormat.RGB555:
            return self.render_rgb555(data, width, height)
        elif pixel_format in [PixelFormat.BGR, PixelFormat.BGR888]:
            return self.render_bgr888(data, width, height)
        elif pixel_format == PixelFormat.BGR565:
            return self.render_bgr565(data, width, height)
        elif pixel_format == PixelFormat.BGR555:
            return self.render_bgr555(data, width, height)
        elif pixel_format in [PixelFormat.RGBA, PixelFormat.RGBA8888]:
            return self.render_rgba8888(data, width, height)
        elif pixel_format == PixelFormat.RGBA5551:
            return self.render_rgba5551(data, width, height)
        elif pixel_format in [PixelFormat.BGRA, PixelFormat.BGRA8888]:
            return self.render_bgra8888(data, width, height)
        elif pixel_format == PixelFormat.BGRA5551:
            return self.render_bgra5551(data, width, height)
        elif pixel_format == PixelFormat.HSV:
            return self.render_hsv(data, width, height)
        elif pixel_format == PixelFormat.YUV_NV12:
            return self.render_yuv_nv12(data, width, height)
        elif pixel_format == PixelFormat.YUV_NV21:
            return self.render_yuv_nv21(data, width, height)
        elif pixel_format == PixelFormat.YUV_I420:
            return self.render_yuv_i420(data, width, height)
        elif pixel_format == PixelFormat.YUV_YV12:
            return self.render_yuv_yv12(data, width, height)
        else:
            raise ValueError(f"Unsupported pixel format: {pixel_format}")

    def display(self, image: np.ndarray, window_name: str = "Rendered Image") -> None:
        """
        Display rendered image
        
        Args:
            image: Rendered BGR image
            window_name: Name of the display window
        """
        cv2.imshow(window_name, image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

    def save(self, image: np.ndarray, filename: str) -> None:
        """
        Save rendered image to file
        
        Args:
            image: Rendered BGR image
            filename: Output filename
        """
        cv2.imwrite(filename, image)