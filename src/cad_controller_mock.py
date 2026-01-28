"""
模拟CAD控制器 - 用于在Linux环境下测试CAD MCP服务
"""
import logging
import os
import json
import sys
from typing import Any, Dict, List, Optional, Tuple, Union

# 读取配置文件
config_path = os.path.join(os.path.dirname(__file__), 'config.json')
with open(config_path, 'r', encoding='utf-8') as f:
    config = json.load(f)

logger = logging.getLogger('cad_controller_mock')

class MockEntity:
    """模拟CAD实体对象"""
    def __init__(self, entity_type: str, **kwargs):
        self.entity_type = entity_type
        self.Handle = f"MOCK_ENTITY_{entity_type}_{id(self)}"
        self.properties = kwargs
        logger.info(f"创建模拟实体: {self.entity_type}, 属性: {kwargs}")
    
    def __str__(self):
        return f"MockEntity({self.entity_type}, {self.Handle})"

class CADController:
    """模拟CAD控制器类，用于在非Windows环境下测试"""
    
    def __init__(self):
        """初始化模拟CAD控制器"""
        self.app = True  # 模拟已启动
        self.doc = True  # 模拟文档
        self.entities = {}  # 存储已创建图形的实体引用
        # 从配置文件加载参数
        self.startup_wait_time = config["cad"]["startup_wait_time"]
        self.command_delay = config["cad"]["command_delay"]
        self.cad_type = config["cad"]["type"]
        self.valid_lineweights = [0, 5, 9, 13, 15, 18, 20, 25, 30, 35, 40, 50, 53, 60, 70, 80, 90, 100, 106, 120, 140, 158, 200, 211]
        logger.info(f"模拟CAD控制器已初始化 (平台: {sys.platform})")
    
    def start_cad(self) -> bool:
        """模拟启动CAD"""
        logger.info(f"模拟启动CAD ({self.cad_type})")
        self.app = True
        self.doc = True
        return True
    
    def is_running(self) -> bool:
        """检查CAD是否正在运行"""
        return self.app is not None and self.doc is not None
    
    def draw_line(self, start_point: List[float], end_point: List[float], 
                  layer: Optional[str] = None, color: Any = None, 
                  lineweight: Optional[float] = None) -> MockEntity:
        """绘制直线"""
        entity = MockEntity("line", 
                          start_point=start_point, 
                          end_point=end_point,
                          layer=layer,
                          color=color,
                          lineweight=lineweight)
        logger.info(f"模拟绘制直线: {start_point} -> {end_point}")
        return entity
    
    def draw_circle(self, center: List[float], radius: float,
                    layer: Optional[str] = None, color: Any = None,
                    lineweight: Optional[float] = None) -> MockEntity:
        """绘制圆"""
        entity = MockEntity("circle",
                          center=center,
                          radius=radius,
                          layer=layer,
                          color=color,
                          lineweight=lineweight)
        logger.info(f"模拟绘制圆: 中心={center}, 半径={radius}")
        return entity
    
    def draw_arc(self, center: List[float], radius: float,
                 start_angle: float, end_angle: float,
                 layer: Optional[str] = None, color: Any = None,
                 lineweight: Optional[float] = None) -> MockEntity:
        """绘制弧"""
        entity = MockEntity("arc",
                          center=center,
                          radius=radius,
                          start_angle=start_angle,
                          end_angle=end_angle,
                          layer=layer,
                          color=color,
                          lineweight=lineweight)
        logger.info(f"模拟绘制弧: 中心={center}, 半径={radius}, 角度={start_angle}°-{end_angle}°")
        return entity
    
    def draw_polyline(self, points: List[List[float]], closed: bool = False,
                      layer: Optional[str] = None, color: Any = None,
                      lineweight: Optional[float] = None) -> MockEntity:
        """绘制多段线"""
        entity = MockEntity("polyline",
                          points=points,
                          closed=closed,
                          layer=layer,
                          color=color,
                          lineweight=lineweight)
        logger.info(f"模拟绘制多段线: {len(points)}个点, 闭合={closed}")
        return entity
    
    def draw_rectangle(self, corner1: List[float], corner2: List[float],
                       layer: Optional[str] = None, color: Any = None,
                       lineweight: Optional[float] = None) -> MockEntity:
        """绘制矩形"""
        entity = MockEntity("rectangle",
                          corner1=corner1,
                          corner2=corner2,
                          layer=layer,
                          color=color,
                          lineweight=lineweight)
        logger.info(f"模拟绘制矩形: {corner1} -> {corner2}")
        return entity
    
    def draw_text(self, position: List[float], text: str, height: float = 2.5,
                  rotation: float = 0, layer: Optional[str] = None,
                  color: Any = None) -> MockEntity:
        """添加文本"""
        entity = MockEntity("text",
                          position=position,
                          text=text,
                          height=height,
                          rotation=rotation,
                          layer=layer,
                          color=color)
        logger.info(f"模拟添加文本: '{text}' 在 {position}")
        return entity
    
    def draw_hatch(self, points: List[List[float]], pattern_name: str = "SOLID",
                   scale: float = 1.0, layer: Optional[str] = None,
                   color: Any = None) -> MockEntity:
        """绘制填充"""
        entity = MockEntity("hatch",
                          points=points,
                          pattern_name=pattern_name,
                          scale=scale,
                          layer=layer,
                          color=color)
        logger.info(f"模拟绘制填充: {len(points)}个点, 图案={pattern_name}")
        return entity
    
    def add_dimension(self, start_point: List[float], end_point: List[float],
                      text_position: Optional[List[float]] = None,
                      textheight: float = 5, layer: Optional[str] = None,
                      color: Any = None) -> MockEntity:
        """添加线性标注"""
        entity = MockEntity("dimension",
                          start_point=start_point,
                          end_point=end_point,
                          text_position=text_position,
                          textheight=textheight,
                          layer=layer,
                          color=color)
        logger.info(f"模拟添加标注: {start_point} -> {end_point}")
        return entity
    
    def save_drawing(self, file_path: str) -> bool:
        """保存图纸"""
        logger.info(f"模拟保存图纸到: {file_path}")
        # 模拟保存，不实际创建文件
        return True
    
    def erase_entity(self, entity_id: str) -> bool:
        """删除实体"""
        logger.info(f"模拟删除实体: {entity_id}")
        return True
    
    def create_layer(self, layer_name: str, color: int = 7) -> bool:
        """创建图层"""
        logger.info(f"模拟创建图层: {layer_name}, 颜色={color}")
        return True
    
    def move_entity(self, entity_id: str, from_point: List[float], 
                    to_point: List[float]) -> bool:
        """移动实体"""
        logger.info(f"模拟移动实体 {entity_id}: {from_point} -> {to_point}")
        return True
    
    def rotate_entity(self, entity_id: str, base_point: List[float],
                      rotation_angle: float) -> bool:
        """旋转实体"""
        logger.info(f"模拟旋转实体 {entity_id}: 基点={base_point}, 角度={rotation_angle}°")
        return True
    
    def scale_entity(self, entity_id: str, base_point: List[float],
                     scale_factor: float) -> bool:
        """缩放实体"""
        logger.info(f"模拟缩放实体 {entity_id}: 基点={base_point}, 比例={scale_factor}")
        return True
    
    def draw_wall(self, start_point: List[float], end_point: List[float],
                  width: float = 10.0) -> List[MockEntity]:
        """绘制墙体"""
        entity = MockEntity("wall",
                          start_point=start_point,
                          end_point=end_point,
                          width=width)
        logger.info(f"模拟绘制墙体: {start_point} -> {end_point}, 宽度={width}")
        return [entity]
    
    def draw_electrical_symbol(self, symbol_type: str, insertion_point: List[float],
                               scale: float = 1.0, rotation: float = 0.0) -> MockEntity:
        """绘制电气符号"""
        entity = MockEntity("electrical_symbol",
                          symbol_type=symbol_type,
                          insertion_point=insertion_point,
                          scale=scale,
                          rotation=rotation)
        logger.info(f"模拟绘制电气符号: {symbol_type} 在 {insertion_point}")
        return entity