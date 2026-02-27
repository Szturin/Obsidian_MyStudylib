# UIFloatDraw

> UI绘制浮点数函数

#函数 #裁判系统 #UI绘制

---

## 函数原型

```c
void UIFloatDraw(Graph_Data_t *graph, char graphname[3],
                 uint32_t Graph_Operate, uint32_t Graph_Layer,
                 uint32_t Graph_Color, uint32_t Graph_Size,
                 uint32_t Graph_Digit, uint32_t Graph_Width,
                 uint32_t Start_x, uint32_t Start_y,
                 int32_t Graph_Float);
```

---

## 参数说明

| 参数 | 类型 | 说明 |
|------|------|------|
| `graph` | `Graph_Data_t*` | 图形数据输出缓冲区 |
| `graphname` | `char[3]` | 图形名称(3字符唯一标识) |
| `Graph_Operate` | `uint32_t` | 操作类型 |
| `Graph_Layer` | `uint32_t` | 图层号(0-9) |
| `Graph_Color` | `uint32_t` | 颜色 |
| `Graph_Size` | `uint32_t` | 字体大小 |
| `Graph_Digit` | `uint32_t` | 小数位数 |
| `Graph_Width` | `uint32_t` | 线宽 |
| `Start_x` | `uint32_t` | 起始X坐标 |
| `Start_y` | `uint32_t` | 起始Y坐标 |
| `Graph_Float` | `int32_t` | 浮点数值×1000 |

---

## 注意事项

浮点数需要乘以1000后传入，例如显示3.14需传入3140。

---

## 使用示例

```c
#include "referee_UI.h"

extern referee_info_t *referee_info;

// 显示底盘速度
void Draw_Chassis_Speed(float speed) {
    Graph_Data_t num;

    // speed乘以1000
    int32_t speed_val = (int32_t)(speed * 1000);

    UIFloatDraw(&num, "SPD", 2, 1, 2, 20, 2, 2,
                100, 800, speed_val);  // 显示2位小数

    UIGraphRefresh(&referee_info->referee_id, 1, num);
}

// 显示云台角度
void Draw_Gimbal_Angle(float yaw, float pitch) {
    Graph_Data_t yaw_num, pitch_num;

    UIFloatDraw(&yaw_num, "YAW", 2, 1, 8, 18, 1, 2,
                1700, 900, (int32_t)(yaw * 1000));

    UIFloatDraw(&pitch_num, "PIT", 2, 1, 8, 18, 1, 2,
                1700, 860, (int32_t)(pitch * 1000));

    UIGraphRefresh(&referee_info->referee_id, 2, yaw_num, pitch_num);
}

// 显示超级电容电压
void Draw_Cap_Voltage(float voltage) {
    Graph_Data_t cap;

    UIFloatDraw(&cap, "CAP", 2, 2, 2, 22, 2, 2,
                150, 750, (int32_t)(voltage * 1000));

    UIGraphRefresh(&referee_info->referee_id, 1, cap);
}
```

---

## 相关链接

- [[referee_UI]] - UI绘制模块
- [[UIGraphRefresh]] - 图形刷新
- [[UIIntDraw]] - 绘制整数
- [[UICharDraw]] - 绘制字符串
- [[HOME]] - 返回主页
