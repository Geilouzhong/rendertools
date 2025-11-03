# MCP Tool Project

这是一个使用 uv 构建的 MCP 工具项目。

## 项目结构

- `main.py`: 主程序入口
- `pyproject.toml`: 项目配置文件
- `pixel_renderer.py`: 像素渲染API模块
- `mcp_service.py`: MCP服务封装模块
- `pixel_display_mcp.py`: 基于stdio的MCP服务，用于显示像素文件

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

## MCP服务

本项目还提供了一个基于FastAPI的MCP服务，可以通过HTTP接口远程调用像素渲染功能。

### API端点

- `GET /` - 根路径，返回服务信息
- `GET /health` - 健康检查
- `GET /formats` - 获取所有支持的像素格式
- `POST /render` - 渲染像素数据
- `POST /render/file` - 通过文件上传渲染像素数据

### 启动服务

```bash
uvicorn mcp_service:app --host 0.0.0.0 --port 8000
```

### 使用示例

使用curl调用渲染接口:

```bash
# 准备像素数据并进行base64编码
# 发送POST请求
curl -X POST "http://localhost:8000/render" \
     -H "Content-Type: application/json" \
     -d '{
           "data": "base64_encoded_pixel_data",
           "width": 200,
           "height": 150,
           "pixel_format": "RGB",
           "dtype": "uint8"
         }'
```

## 基于stdio的MCP服务

本项目提供了一个基于stdio的MCP服务，专门用于解析文件名中的像素信息并显示图像。

### 文件命名规范

文件名格式：`name-<width>x<height>.<format>`

示例：
- `texture-256x256.rgb565` - 256x256的RGB565格式图像
- `image-1920x1080.rgba8888` - 1920x1080的RGBA8888格式图像
- `frame-640x480.gray` - 640x480的灰度图像

### 启动服务

```bash
uv run python pixel_display_mcp.py
```

### 使用方法

通过MCP协议调用 [display_pixel_file](file:///d:/project/mcpproj/renderTools/mcp-tool-project/pixel_display_mcp.py#L132-L149) 工具，传入文件路径参数：

```json
{
  "file_path": "path/to/texture-256x256.rgb565"
}
```

## FastMCP服务

本项目也支持使用FastMCP框架构建的服务，提供了与stdio版本相同的功能。

### 启动FastMCP服务

```bash
uv run python pixel_display_mcp.py
```

FastMCP服务将自动检测运行环境并选择合适的通信方式（stdio或HTTP）。

## 安装依赖

```bash
uv sync
```

## 运行项目

```bash
uv run main.py
```