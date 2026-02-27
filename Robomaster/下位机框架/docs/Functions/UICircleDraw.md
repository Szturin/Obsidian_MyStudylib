# UICircleDraw

> UI绘制圆形函数

#函数 #裁判系统 #UI绘制

---

## 函数原型

```c
void UICircleDraw(Graph_Data_t *graph, char graphname[3],
                  uint32_t Graph_Operate, uint32_t Graph_Layer,
                  uint32_t Graph_Color, uint32_t Graph_Width,
                  uint32_t Start_x, uint32_t Start_y,
                  uint32_t Graph_Radius);
```

---

## 参数说明

| 参数 | 类型 | 说明 |
|------|------|------|
| `graph` | `Graph_Data_t*` | 图形数据输出缓冲区 |
| `graphname` | `char[3]` | 图形名称(3字符唯一标识) |
| `Graph_Operate` | `uint32_t` | 操作类型(0空/1新增/2修改/3删除) |
| `Graph_Layer` | `uint32_t` | 图层号(0-9) |
| `Graph_Color` | `uint32_t` | 颜色 |
| `Graph_Width` | `uint32_t` | 线宽(像素) |
| `Start_x` | `uint32_t` | 圆心X坐标 |
| `Start_y` | `uint32_t` | 圆心Y坐标 |
| `Graph_Radius` | `uint32_t` | 半径(像素) |

---

## 使用示例

```c
#include "referee_UI.h"

extern referee_info_t *referee_info;

// 绘制瞄准圆环
void Draw_Aim_Circle(void) {
    Graph_Data_t circle;

    UICircleDraw(&circle, "AC1", 1, 0, 2, 2,
                 960, 540, 50);  // 绿色圆环，半径50

    UIGraphRefresh(&referee_info->referee_id, 1, circle);
}

// 绘制超级电容电量指示
void Draw_Cap_Indicator(float cap_percent) {
    Graph_Data_t circle;
    uint32_t color = (cap_percent > 50) ? 2 : 1;  // 高于50%绿色，否则黄色
    uint32_t radius = (uint32_t)(cap_percent * 0.5f);  // 半径随电量变化

    UICircleDraw(&circle, "CAP", 2, 1, color, 3,
                 100, 100, radius);

    UIGraphRefresh(&referee_info->referee_id, 1, circle);
}
```

---

## 相关链接

- [[referee_UI]] - UI绘制模块
- [[UIGraphRefresh]] - 图形刷新
- [[UILineDraw]] - 绘制直线
- [[UIOvalDraw]] - 绘制椭圆
- [[HOME]] - 返回主页
