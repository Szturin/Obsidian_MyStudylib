# UICharDraw

> UI绘制字符串函数

#函数 #裁判系统 #UI绘制

---

## 函数原型

```c
void UICharDraw(String_Data_t *graph, char graphname[3],
                uint32_t Graph_Operate, uint32_t Graph_Layer,
                uint32_t Graph_Color, uint32_t Graph_Size,
                uint32_t Graph_Width, uint32_t Start_x,
                uint32_t Start_y, char *fmt, ...);
```

---

## 参数说明

| 参数 | 类型 | 说明 |
|------|------|------|
| `graph` | `String_Data_t*` | 字符串数据输出缓冲区 |
| `graphname` | `char[3]` | 图形名称(3字符唯一标识) |
| `Graph_Operate` | `uint32_t` | 操作类型 |
| `Graph_Layer` | `uint32_t` | 图层号(0-9) |
| `Graph_Color` | `uint32_t` | 颜色 |
| `Graph_Size` | `uint32_t` | 字体大小 |
| `Graph_Width` | `uint32_t` | 线宽 |
| `Start_x` | `uint32_t` | 起始X坐标 |
| `Start_y` | `uint32_t` | 起始Y坐标 |
| `fmt` | `char*` | 格式字符串(支持printf格式) |
| `...` | - | 可变参数 |

---

## 字符串限制

- 最大长度：30字符
- 支持printf格式化

---

## 使用示例

```c
#include "referee_UI.h"

extern referee_info_t *referee_info;

// 显示模式标签
void Draw_Mode_Label(const char *mode_name) {
    String_Data_t str;

    UICharDraw(&str, "MOD", 2, 0, 8, 20, 2,
               100, 950, "%s", mode_name);

    UICharRefresh(&referee_info->referee_id, str);
}

// 显示底盘状态
void Draw_Chassis_Status(chassis_mode_e mode) {
    String_Data_t str;
    const char *mode_str;

    switch(mode) {
        case CHASSIS_FREE: mode_str = "FREE"; break;
        case CHASSIS_ROTATE: mode_str = "SPIN"; break;
        case CHASSIS_FOLLOW_GIMBAL_YAW: mode_str = "FOLLOW"; break;
        default: mode_str = "STOP"; break;
    }

    UICharDraw(&str, "CHS", 2, 1, 2, 18, 2,
               100, 850, "CHASSIS:%s", mode_str);

    UICharRefresh(&referee_info->referee_id, str);
}

// 显示自瞄状态
void Draw_Vision_Status(uint8_t aim_enabled, uint8_t target_found) {
    String_Data_t str;
    uint32_t color = target_found ? 2 : 1;  // 找到目标绿色

    UICharDraw(&str, "VIS", 2, 2, color, 18, 2,
               1600, 950, "AIM:%s", aim_enabled ? "ON" : "OFF");

    UICharRefresh(&referee_info->referee_id, str);
}
```

---

## 相关链接

- [[referee_UI]] - UI绘制模块
- [[UICharRefresh]] - 字符串刷新
- [[UIFloatDraw]] - 绘制浮点数
- [[UIIntDraw]] - 绘制整数
- [[HOME]] - 返回主页
