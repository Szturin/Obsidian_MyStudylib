# UIIntDraw

> UI绘制整数函数

#函数 #裁判系统 #UI绘制

---

## 函数原型

```c
void UIIntDraw(Graph_Data_t *graph, char graphname[3],
               uint32_t Graph_Operate, uint32_t Graph_Layer,
               uint32_t Graph_Color, uint32_t Graph_Size,
               uint32_t Graph_Width, uint32_t Start_x,
               uint32_t Start_y, int32_t Graph_Integer);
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
| `Graph_Width` | `uint32_t` | 线宽 |
| `Start_x` | `uint32_t` | 起始X坐标 |
| `Start_y` | `uint32_t` | 起始Y坐标 |
| `Graph_Integer` | `int32_t` | 整数值 |

---

## 使用示例

```c
#include "referee_UI.h"

extern referee_info_t *referee_info;

// 显示血量
void Draw_HP(uint16_t hp) {
    Graph_Data_t hp_num;

    UIIntDraw(&hp_num, "HP0", 2, 1, 2, 24, 2,
              960, 100, (int32_t)hp);

    UIGraphRefresh(&referee_info->referee_id, 1, hp_num);
}

// 显示弹丸数量
void Draw_Bullet_Count(int count) {
    Graph_Data_t bullet;
    uint32_t color = (count > 50) ? 2 : 1;  // 低于50黄色警告

    UIIntDraw(&bullet, "BLT", 2, 2, color, 20, 2,
              1800, 500, count);

    UIGraphRefresh(&referee_info->referee_id, 1, bullet);
}

// 显示热量值
void Draw_Heat(uint16_t heat, uint16_t limit) {
    Graph_Data_t heat_num;
    uint32_t color = (heat > limit * 0.8f) ? 0 : 2;  // 超80%变红

    UIIntDraw(&heat_num, "HET", 2, 1, color, 18, 2,
              1700, 200, (int32_t)heat);

    UIGraphRefresh(&referee_info->referee_id, 1, heat_num);
}
```

---

## 相关链接

- [[referee_UI]] - UI绘制模块
- [[UIGraphRefresh]] - 图形刷新
- [[UIFloatDraw]] - 绘制浮点数
- [[UICharDraw]] - 绘制字符串
- [[HOME]] - 返回主页
