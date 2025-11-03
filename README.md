# MCP Tool Project

这是一个使用 uv 构建的 MCP 工具项目。

## 项目结构

- `main.py`: 主程序入口
- `pyproject.toml`: 项目配置文件
- `pixel_renderer.py`: 像素渲染API模块

## 像素渲染API

本项目提供了一套基于OpenCV的API，用于渲染各种像素格式的数据：

### 支持的像素格式

#### 灰度格式
- GRAY/GRAY8: 8位灰度图像
- GRAY16: 16位灰度图像
- GRAYA/GRAYA88: 带Alpha通道的灰度图像 (灰度和Alpha各8位)
- GRAYA1616: 带Alpha通道的灰度图像 (灰度和Alpha各16位)

#### RGB格式
- RGB/RGB888: 24位RGB (8位/通道)
- RGB565: 16位RGB (R:5位, G:6位, B:5位)
- RGB555: 15位RGB (5位/通道)
- RGB444: 12位RGB (4位/通道)
- RGB101010: 30位RGB (10位/通道)

#### BGR格式
- BGR/BGR888: 24位BGR (8位/通道)
- BGR565: 16位BGR (B:5位, G:6位, R:5位)
- BGR555: 15位BGR (5位/通道)

#### RGBA格式
- RGBA/RGBA8888: 32位RGBA (8位/通道)
- RGBA5551: 16位RGBA (R:5位, G:5位, B:5位, A:1位)
- RGBA4444: 16位RGBA (4位/通道)
- RGBA1010102: 32位RGBA (RGB:10位/通道, A:2位)

#### BGRA格式
- BGRA/BGRA8888: 32位BGRA (8位/通道)
- BGRA5551: 16位BGRA (B:5位, G:5位, R:5位, A:1位)
- BGRA4444: 16位BGRA (4位/通道)

#### 其他格式
- HSV: 色相、饱和度、明度色彩空间
- YUV系列: 包括NV12、NV21、I420、YV12等格式

### 使用方法

```python
from pixel_renderer import PixelRenderer, PixelFormat
import numpy as np

# 创建渲染器实例
renderer = PixelRenderer()

# 准备像素数据（以带Alpha通道的灰度图像为例）
width, height = 200, 150
# 创建灰度+Alpha数据 (每个像素包含灰度值和Alpha值)
graya_data = np.random.randint(0, 256, (height, width, 2), dtype=np.uint8)
# 第一通道是灰度值，第二通道是Alpha值

# 渲染图像
rendered_image = renderer.render(graya_data.flatten(), width, height, PixelFormat.GRAYA)

# 显示或保存图像
renderer.save(rendered_image, "output.png")
```

## 安装依赖

```bash
uv sync
```

## 运行项目

```bash
uv run main.py
```