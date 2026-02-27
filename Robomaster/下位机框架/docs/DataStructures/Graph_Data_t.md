# Graph_Data_t

> 裁判系统UI图形数据结构

#数据结构 #裁判系统 #UI

---

## 定义

```c
typedef struct {
    uint8_t graphic_name[3];     // 图形名称(唯一标识)
    uint32_t operate_tpye : 3;   // 操作类型
    uint32_t graphic_tpye : 3;   // 图形类型
    uint32_t layer : 4;          // 图层(0-9)
    uint32_t color : 4;          // 颜色
    uint32_t start_angle : 9;    // 起始角度
    uint32_t end_angle : 9;      // 终止角度
    uint32_t width : 10;         // 线宽
    uint32_t start_x : 11;       // 起点X坐标
    uint32_t start_y : 11;       // 起点Y坐标
    uint32_t radius : 10;        // 半径
    uint32_t end_x : 11;         // 终点X坐标
    uint32_t end_y : 11;         // 终点Y坐标
} Graph_Data_t;
```

---

## 成员说明

| 成员 | 位宽 | 范围 | 说明 |
|------|------|------|------|
| `graphic_name` | 24bit | - | 图形唯一标识符 |
| `operate_tpye` | 3bit | 1-3 | 操作类型(增/改/删) |
| `graphic_tpye` | 3bit | 0-7 | 图形类型 |
| `layer` | 4bit | 0-9 | 图层号 |
| `color` | 4bit | 0-8 | 颜色 |
| `start_angle` | 9bit | 0-360 | 起始角度(圆弧用) |
| `end_angle` | 9bit | 0-360 | 终止角度(圆弧用) |
| `width` | 10bit | 0-1023 | 线宽 |
| `start_x` | 11bit | 0-1920 | 起点X |
| `start_y` | 11bit | 0-1080 | 起点Y |
| `radius` | 10bit | 0-1023 | 半径 |
| `end_x` | 11bit | 0-1920 | 终点X |
| `end_y` | 11bit | 0-1080 | 终点Y |

---

## 操作类型 (UI_Graph_Operate_e)

| 枚举值 | 值 | 说明 |
|--------|------|------|
| `UI_Graph_ADD` | 1 | 添加图形 |
| `UI_Graph_Change` | 2 | 修改图形 |
| `UI_Graph_Del` | 3 | 删除图形 |

---

## 图形类型 (UI_Graph_Type_e)

| 枚举值 | 值 | 说明 | 使用的坐标 |
|--------|------|------|------------|
| `UI_Graph_Line` | 0 | 直线 | start→end |
| `UI_Graph_Rectangle` | 1 | 矩形 | start(左上)→end(右下) |
| `UI_Graph_Circle` | 2 | 整圆 | start(圆心), radius |
| `UI_Graph_Ellipse` | 3 | 椭圆 | start(圆心), end_x(半轴a), end_y(半轴b) |
| `UI_Graph_Arc` | 4 | 圆弧 | start(圆心), radius, start_angle→end_angle |
| `UI_Graph_Float` | 5 | 浮点数 | start(位置), 数值存于特殊位 |
| `UI_Graph_Int` | 6 | 整数 | start(位置), 数值存于特殊位 |
| `UI_Graph_Char` | 7 | 字符 | start(位置), 配合String_Data_t |

---

## 颜色 (UI_Graph_Color_e)

| 枚举值 | 值 | 颜色 |
|--------|------|------|
| `UI_Color_Main` | 0 | 红蓝主色(根据队伍) |
| `UI_Color_Yellow` | 1 | 黄色 |
| `UI_Color_Green` | 2 | 绿色 |
| `UI_Color_Orange` | 3 | 橙色 |
| `UI_Color_Purplish_red` | 4 | 紫红色 |
| `UI_Color_Pink` | 5 | 粉色 |
| `UI_Color_Cyan` | 6 | 青色 |
| `UI_Color_Black` | 7 | 黑色 |
| `UI_Color_White` | 8 | 白色 |

---

## 使用示例

```c
#include "referee_protocol.h"

// 绘制瞄准线
void Draw_AimLine(void) {
    Graph_Data_t line;

    // 设置图形名称
    line.graphic_name[0] = 'A';
    line.graphic_name[1] = 'I';
    line.graphic_name[2] = 'M';

    // 设置图形属性
    line.operate_tpye = UI_Graph_ADD;
    line.graphic_tpye = UI_Graph_Line;
    line.layer = 0;
    line.color = UI_Color_Green;
    line.width = 2;

    // 设置坐标(屏幕中心水平线)
    line.start_x = 860;
    line.start_y = 540;
    line.end_x = 1060;
    line.end_y = 540;

    // 发送图形
    UI_Draw_Line(&line);
}

// 绘制血量圆环
void Draw_HP_Circle(float hp_percent) {
    Graph_Data_t arc;

    arc.graphic_name[0] = 'H';
    arc.graphic_name[1] = 'P';
    arc.graphic_name[2] = '1';

    arc.operate_tpye = UI_Graph_Change;
    arc.graphic_tpye = UI_Graph_Arc;
    arc.layer = 1;
    arc.color = (hp_percent > 0.3f) ? UI_Color_Green : UI_Color_Orange;
    arc.width = 5;

    arc.start_x = 960;    // 圆心X
    arc.start_y = 540;    // 圆心Y
    arc.radius = 50;
    arc.start_angle = 0;
    arc.end_angle = (uint32_t)(hp_percent * 360);

    UI_Draw_Arc(&arc);
}
```

---

## 屏幕坐标系

```
(0,1080)─────────────────(1920,1080)
    │                        │
    │      操作手屏幕        │
    │                        │
    │      (960,540)         │
    │         中心           │
    │                        │
(0,0)────────────────────(1920,0)
```

---

## 注意事项

- `graphic_name` 必须唯一，用于修改和删除
- 坐标原点在左下角
- 分辨率为1920×1080
- 图层0在最底层

---

## 相关链接

- [[referee_protocol]] - 裁判系统协议
- [[referee_UI]] - UI绘制模块
- [[String_Data_t]] - 字符串数据结构
- [[HOME]] - 返回主页
