#!/usr/bin/env python3
"""
MCP服务：解析文件名中的像素信息并显示图像
文件名格式：xxx-<width>x<height>.<format>
例如：image-256x256.argb8888
"""

import asyncio
import json
import sys
import os
import re
import numpy as np
from pathlib import Path

from pixel_renderer import PixelRenderer, PixelFormat

# 使用fastmcp而不是mcp
import fastmcp as fm


def parse_filename(filename: str) -> tuple[int, int, PixelFormat]:
    """
    解析文件名，提取宽高和像素格式信息
    文件名格式：name-<width>x<height>.<format>
    例如：image-256x256.argb8888
    """
    # 获取不带路径的文件名
    basename = Path(filename).name
    
    # 匹配格式：name-<width>x<height>.<format>
    pattern = r'.*-(\d+)x(\d+)\.([a-zA-Z0-9]+)'
    match = re.match(pattern, basename)
    
    if not match:
        raise ValueError(f"Invalid filename format: {filename}. Expected format: name-<width>x<height>.<format>")
    
    width = int(match.group(1))
    height = int(match.group(2))
    format_str = match.group(3).upper()
    
    # 映射格式字符串到PixelFormat枚举
    format_mapping = {
        'GRAY': PixelFormat.GRAY,
        'GRAY8': PixelFormat.GRAY8,
        'GRAY16': PixelFormat.GRAY16,
        'GRAYA': PixelFormat.GRAYA,
        'GRAYA88': PixelFormat.GRAYA88,
        'GRAYA1616': PixelFormat.GRAYA1616,
        'RGB': PixelFormat.RGB,
        'RGB888': PixelFormat.RGB888,
        'RGB565': PixelFormat.RGB565,
        'RGB555': PixelFormat.RGB555,
        'RGB444': PixelFormat.RGB444,
        'RGB101010': PixelFormat.RGB101010,
        'BGR': PixelFormat.BGR,
        'BGR888': PixelFormat.BGR888,
        'BGR565': PixelFormat.BGR565,
        'BGR555': PixelFormat.BGR555,
        'RGBA': PixelFormat.RGBA,
        'RGBA8888': PixelFormat.RGBA8888,
        'RGBA5551': PixelFormat.RGBA5551,
        'RGBA4444': PixelFormat.RGBA4444,
        'RGBA1010102': PixelFormat.RGBA1010102,
        'BGRA': PixelFormat.BGRA,
        'BGRA8888': PixelFormat.BGRA8888,
        'BGRA5551': PixelFormat.BGRA5551,
        'BGRA4444': PixelFormat.BGRA4444,
        'HSV': PixelFormat.HSV,
        'YUV': PixelFormat.YUV,
        'YUV_NV12': PixelFormat.YUV_NV12,
        'YUV_NV21': PixelFormat.YUV_NV21,
        'YUV_I420': PixelFormat.YUV_I420,
        'YUV_YV12': PixelFormat.YUV_YV12,
        'ARGB8888': PixelFormat.RGBA8888,  # Treat ARGB as RGBA
        'ABGR8888': PixelFormat.BGRA8888,  # Treat ABGR as BGRA
    }
    
    if format_str not in format_mapping:
        raise ValueError(f"Unsupported pixel format: {format_str}")
    
    return width, height, format_mapping[format_str]


def load_pixel_data(file_path: str, width: int, height: int, pixel_format: PixelFormat) -> np.ndarray:
    """
    加载像素数据文件
    """
    # 根据格式确定数据类型大小
    dtype = np.uint8
    if pixel_format in [PixelFormat.GRAY16, PixelFormat.GRAYA1616]:
        dtype = np.uint16
    
    # 读取二进制数据
    with open(file_path, 'rb') as f:
        data = np.frombuffer(f.read(), dtype=dtype)
    
    return data


async def display_pixel_file(file_path: str):
    """
    解析并显示像素文件
    """
    try:
        # 解析文件名
        width, height, pixel_format = parse_filename(file_path)
        print(f"Parsed file info: {width}x{height}, format: {pixel_format}", file=sys.stderr)
        
        # 加载像素数据
        pixel_data = load_pixel_data(file_path, width, height, pixel_format)
        print(f"Loaded pixel data: {len(pixel_data)} bytes", file=sys.stderr)
        
        # 渲染图像
        renderer = PixelRenderer()
        rendered_image = renderer.render(pixel_data, width, height, pixel_format)
        print(f"Rendered image shape: {rendered_image.shape}", file=sys.stderr)
        
        # 显示图像
        window_name = f"{Path(file_path).stem} ({width}x{height})"
        renderer.display(rendered_image, window_name)
        
        return True
    except Exception as e:
        print(f"Error displaying pixel file: {str(e)}", file=sys.stderr)
        return False


# 创建FastMCP实例
mcp = fm.FastMCP("pixel-display-mcp")


@mcp.tool()
def display_pixel_file_tool(file_path: str):
    """
    Display a pixel file by parsing its filename for dimensions and format
    file_path: Path to the pixel file with embedded info (e.g., image-256x256.argb8888)
    """
    if not os.path.exists(file_path):
        return f"File not found: {file_path}"
    
    display_pixel_file(file_path)
    return f"Successfully displayed: {file_path}"


if __name__ == "__main__":
    # 运行MCP服务器
    mcp.run()