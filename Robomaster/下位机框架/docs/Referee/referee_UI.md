# referee_UI

> 裁判系统UI绘制模块

#裁判系统 #UI #图形

---

## 概述

| 属性 | 值 |
|------|------|
| 头文件 | `referee_UI.h` |
| 源文件 | `referee_UI.c` |
| 位置 | `RM_APP/referee/` |

UI模块提供在操作手客户端绘制自定义图形的接口。

---

## 图形类型

```c
typedef enum {
    UI_Graph_Line = 0,      // 直线
    UI_Graph_Rectangle = 1, // 矩形
    UI_Graph_Circle = 2,    // 圆形
    UI_Graph_Ellipse = 3,   // 椭圆
    UI_Graph_Arc = 4,       // 圆弧
    UI_Graph_Float = 5,     // 浮点数
    UI_Graph_Int = 6,       // 整数
    UI_Graph_Char = 7,      // 字符串
} UI_Graph_Type_e;
```

---

## 颜色定义

```c
typedef enum {
    UI_Color_Main = 0,         // 红蓝主色
    UI_Color_Yellow = 1,       // 黄色
    UI_Color_Green = 2,        // 绿色
    UI_Color_Orange = 3,       // 橙色
    UI_Color_Purplish_red = 4, // 紫红色
    UI_Color_Pink = 5,         // 粉色
    UI_Color_Cyan = 6,         // 青色
    UI_Color_Black = 7,        // 黑色
    UI_Color_White = 8,        // 白色
} UI_Graph_Color_e;
```

---

## 操作类型

```c
typedef enum {
    UI_Graph_ADD = 1,     // 添加图形
    UI_Graph_Change = 2,  // 修改图形
    UI_Graph_Del = 3,     // 删除图形
} UI_Graph_Operate_e;
```

---

## API 函数

### [[UIDelete]]

删除UI图形

```c
void UIDelete(referee_id_t *_id, uint8_t Del_Operate, uint8_t Del_Layer);
```

**参数**:

| 参数 | 类型 | 说明 |
|------|------|------|
| `_id` | `referee_id_t*` | ID信息 |
| `Del_Operate` | `uint8_t` | 删除操作(0不操作/1删除图层/2删除全部) |
| `Del_Layer` | `uint8_t` | 图层号(0-9) |

---

### [[UILineDraw]]

绘制直线

```c
void UILineDraw(Graph_Data_t *graph,
                char graphname[3],
                uint32_t Graph_Operate,
                uint32_t Graph_Layer,
                uint32_t Graph_Color,
                uint32_t Graph_Width,
                uint32_t Start_x, uint32_t Start_y,
                uint32_t End_x, uint32_t End_y);
```

**参数**:

| 参数 | 说明 |
|------|------|
| `graphname` | 图形名称(3字符唯一标识) |
| `Graph_Operate` | 操作类型(ADD/Change/Del) |
| `Graph_Layer` | 图层(0-9) |
| `Graph_Color` | 颜色 |
| `Graph_Width` | 线宽 |
| `Start_x/y` | 起点坐标 |
| `End_x/y` | 终点坐标 |

---

### [[UIRectangleDraw]]

绘制矩形

```c
void UIRectangleDraw(Graph_Data_t *graph,
                     char graphname[3],
                     uint32_t Graph_Operate,
                     uint32_t Graph_Layer,
                     uint32_t Graph_Color,
                     uint32_t Graph_Width,
                     uint32_t Start_x, uint32_t Start_y,
                     uint32_t End_x, uint32_t End_y);
```

---

### [[UICircleDraw]]

绘制圆形

```c
void UICircleDraw(Graph_Data_t *graph,
                  char graphname[3],
                  uint32_t Graph_Operate,
                  uint32_t Graph_Layer,
                  uint32_t Graph_Color,
                  uint32_t Graph_Width,
                  uint32_t Start_x, uint32_t Start_y,
                  uint32_t Graph_Radius);
```

---

### [[UIFloatDraw]]

绘制浮点数

```c
void UIFloatDraw(Graph_Data_t *graph,
                 char graphname[3],
                 uint32_t Graph_Operate,
                 uint32_t Graph_Layer,
                 uint32_t Graph_Color,
                 uint32_t Graph_Size,
                 uint32_t Graph_Digit,
                 uint32_t Graph_Width,
                 uint32_t Start_x, uint32_t Start_y,
                 int32_t Graph_Float);
```

**注意**: `Graph_Float` 需要乘以1000传入

---

### [[UIIntDraw]]

绘制整数

```c
void UIIntDraw(Graph_Data_t *graph,
               char graphname[3],
               uint32_t Graph_Operate,
               uint32_t Graph_Layer,
               uint32_t Graph_Color,
               uint32_t Graph_Size,
               uint32_t Graph_Width,
               uint32_t Start_x, uint32_t Start_y,
               int32_t Graph_Integer);
```

---

### [[UICharDraw]]

绘制字符串

```c
void UICharDraw(String_Data_t *graph,
                char graphname[3],
                uint32_t Graph_Operate,
                uint32_t Graph_Layer,
                uint32_t Graph_Color,
                uint32_t Graph_Size,
                uint32_t Graph_Width,
                uint32_t Start_x, uint32_t Start_y,
                char *fmt, ...);
```

---

### [[UIGraphRefresh]]

刷新图形（发送）

```c
void UIGraphRefresh(referee_id_t *_id, int cnt, ...);
```

**参数**:

| 参数 | 说明 |
|------|------|
| `_id` | ID信息 |
| `cnt` | 图形数量(1/2/5/7) |
| `...` | Graph_Data_t指针 |

---

### [[UICharRefresh]]

刷新字符串（发送）

```c
void UICharRefresh(referee_id_t *_id, String_Data_t string_Data);
```

---

## 使用示例

### 绘制瞄准线

```c
Graph_Data_t aim_line;

void Draw_AimLine(void) {
    // 绘制水平瞄准线
    UILineDraw(&aim_line, "AL1",
               UI_Graph_ADD,
               0,                    // 图层0
               UI_Color_Green,       // 绿色
               2,                    // 线宽2
               860, 540,             // 起点(屏幕中心左)
               1060, 540);           // 终点(屏幕中心右)

    // 发送
    UIGraphRefresh(&referee->referee_id, 1, &aim_line);
}
```

### 显示数值

```c
Graph_Data_t pitch_value;

void Draw_PitchValue(float pitch) {
    UIFloatDraw(&pitch_value, "PT1",
                UI_Graph_Change,
                1,                    // 图层1
                UI_Color_Yellow,
                20,                   // 字号
                2,                    // 小数位数
                2,                    // 线宽
                100, 800,             // 位置
                (int32_t)(pitch * 1000)); // 数值

    UIGraphRefresh(&referee->referee_id, 1, &pitch_value);
}
```

### 显示模式文字

```c
String_Data_t mode_text;

void Draw_ModeText(const char *mode) {
    UICharDraw(&mode_text, "MD1",
               UI_Graph_Change,
               2,
               UI_Color_White,
               20, 2,
               100, 700,
               "%s", mode);

    UICharRefresh(&referee->referee_id, mode_text);
}
```

---

## 屏幕坐标

- 分辨率: 1920 x 1080
- 原点: 左下角
- X轴: 向右
- Y轴: 向上

---

## 相关链接

- [[裁判系统概览]] - 裁判系统总览
- [[rm_referee]] - 裁判系统核心
- [[referee_task]] - UI任务
- [[HOME]] - 返回主页
