# UIRectangleDraw

> UI绘制矩形函数

#函数 #裁判系统 #UI绘制

---

## 函数原型

```c
void UIRectangleDraw(Graph_Data_t *graph, char graphname[3],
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
| `Graph_Color` | `uint32_t` | 颜色 |
| `Graph_Width` | `uint32_t` | 线宽(像素) |
| `Start_x` | `uint32_t` | 左下角X坐标 |
| `Start_y` | `uint32_t` | 左下角Y坐标 |
| `End_x` | `uint32_t` | 右上角X坐标 |
| `End_y` | `uint32_t` | 右上角Y坐标 |

---

## 使用示例

```c
#include "referee_UI.h"

extern referee_info_t *referee_info;

// 绘制状态框
void Draw_Status_Box(void) {
    Graph_Data_t rect;

    // 左上角状态框
    UIRectangleDraw(&rect, "SB1", 1, 0, 8, 2,
                    50, 900, 200, 1000);  // 白色边框

    UIGraphRefresh(&referee_info->referee_id, 1, rect);
}

// 绘制血量条边框
void Draw_HP_Bar_Frame(void) {
    Graph_Data_t rect;

    UIRectangleDraw(&rect, "HPF", 1, 0, 8, 2,
                    800, 50, 1120, 80);  // 血量条边框

    UIGraphRefresh(&referee_info->referee_id, 1, rect);
}

// 更新目标选择框
void Update_Target_Box(uint32_t x, uint32_t y, uint32_t size) {
    Graph_Data_t rect;

    UIRectangleDraw(&rect, "TGT", 2, 2, 0, 3,
                    x - size/2, y - size/2,
                    x + size/2, y + size/2);  // 红/蓝色目标框

    UIGraphRefresh(&referee_info->referee_id, 1, rect);
}
```

---

## 相关链接

- [[referee_UI]] - UI绘制模块
- [[UIGraphRefresh]] - 图形刷新
- [[UILineDraw]] - 绘制直线
- [[UICircleDraw]] - 绘制圆形
- [[HOME]] - 返回主页
