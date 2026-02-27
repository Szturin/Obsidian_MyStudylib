# UILineDraw

> UI绘制直线函数

#函数 #裁判系统 #UI绘制

---

## 函数原型

```c
void UILineDraw(Graph_Data_t *graph, char graphname[3],
                uint32_t Graph_Operate, uint32_t Graph_Layer,
                uint32_t Graph_Color, uint32_t Graph_Width,
                uint32_t Start_x, uint32_t Start_y,
                uint32_t End_x, uint32_t End_y);
```

---

## 参数说明

| 参数 | 类型 | 说明 |
|------|------|------|
| `graph` | `Graph_Data_t*` | 图形数据输出缓冲区 |
| `graphname` | `char[3]` | 图形名称(3字符唯一标识) |
| `Graph_Operate` | `uint32_t` | 操作类型(0空/1新增/2修改/3删除) |
| `Graph_Layer` | `uint32_t` | 图层号(0-9) |
| `Graph_Color` | `uint32_t` | 颜色(见颜色定义) |
| `Graph_Width` | `uint32_t` | 线宽(像素) |
| `Start_x` | `uint32_t` | 起点X坐标 |
| `Start_y` | `uint32_t` | 起点Y坐标 |
| `End_x` | `uint32_t` | 终点X坐标 |
| `End_y` | `uint32_t` | 终点Y坐标 |

---

## 颜色定义

| 值 | 颜色 |
|----|------|
| 0 | 红蓝(己方) |
| 1 | 黄色 |
| 2 | 绿色 |
| 3 | 橙色 |
| 4 | 紫红 |
| 5 | 粉色 |
| 6 | 青色 |
| 7 | 黑色 |
| 8 | 白色 |

---

## 屏幕坐标系

```
(0, 1080) ────────────────── (1920, 1080)
    │                              │
    │      屏幕 1920x1080          │
    │                              │
(0, 0) ──────────────────── (1920, 0)
```

---

## 使用示例

```c
#include "referee_UI.h"

extern referee_info_t *referee_info;

// 绘制准星十字线
void Draw_Crosshair(void) {
    Graph_Data_t line_h, line_v;

    // 水平线
    UILineDraw(&line_h, "LH1", 1, 0, 2, 2,
               910, 540, 1010, 540);  // 绿色水平线

    // 垂直线
    UILineDraw(&line_v, "LV1", 1, 0, 2, 2,
               960, 490, 960, 590);   // 绿色垂直线

    // 发送刷新
    UIGraphRefresh(&referee_info->referee_id, 2, line_h, line_v);
}

// 更新动态线条
void Update_Line(uint32_t end_x, uint32_t end_y) {
    Graph_Data_t line;

    // 操作类型2表示修改
    UILineDraw(&line, "DL1", 2, 1, 1, 3,
               960, 540, end_x, end_y);  // 黄色动态线

    UIGraphRefresh(&referee_info->referee_id, 1, line);
}
```

---

## 相关链接

- [[referee_UI]] - UI绘制模块
- [[UIGraphRefresh]] - 图形刷新
- [[UICircleDraw]] - 绘制圆形
- [[UIRectangleDraw]] - 绘制矩形
- [[referee_info_t]] - 裁判系统数据
- [[HOME]] - 返回主页
