# UIGraphRefresh

> UI图形刷新发送函数

#函数 #裁判系统 #UI绘制

---

## 函数原型

```c
void UIGraphRefresh(referee_id_t *_id, int cnt, ...);
```

---

## 参数说明

| 参数 | 类型 | 说明 |
|------|------|------|
| `_id` | `referee_id_t*` | 机器人ID信息 |
| `cnt` | `int` | 图形数量(1-7) |
| `...` | `Graph_Data_t` | 图形数据(可变参数) |

---

## 发送数量限制

| 数量 | 命令码 | 数据长度 |
|------|--------|----------|
| 1 | 0x0101 | 15字节 |
| 2 | 0x0102 | 30字节 |
| 5 | 0x0103 | 75字节 |
| 7 | 0x0104 | 105字节 |

---

## 使用示例

```c
#include "referee_UI.h"

extern referee_info_t *referee_info;

// 刷新单个图形
void Refresh_Single(void) {
    Graph_Data_t line;
    UILineDraw(&line, "L01", 1, 0, 2, 2, 0, 540, 1920, 540);

    UIGraphRefresh(&referee_info->referee_id, 1, line);
}

// 刷新多个图形（批量发送更高效）
void Refresh_Multiple(void) {
    Graph_Data_t line1, line2, circle;

    UILineDraw(&line1, "L01", 1, 0, 2, 2, 910, 540, 1010, 540);
    UILineDraw(&line2, "L02", 1, 0, 2, 2, 960, 490, 960, 590);
    UICircleDraw(&circle, "C01", 1, 0, 8, 2, 960, 540, 100);

    // 一次发送3个图形
    UIGraphRefresh(&referee_info->referee_id, 3, line1, line2, circle);
}

// 刷新准星系统
void Refresh_Crosshair(float aim_x, float aim_y) {
    Graph_Data_t h_line, v_line, center, range1, range2;

    // 水平线
    UILineDraw(&h_line, "CH1", 2, 0, 2, 2,
               (uint32_t)(aim_x - 50), (uint32_t)aim_y,
               (uint32_t)(aim_x + 50), (uint32_t)aim_y);

    // 垂直线
    UILineDraw(&v_line, "CH2", 2, 0, 2, 2,
               (uint32_t)aim_x, (uint32_t)(aim_y - 50),
               (uint32_t)aim_x, (uint32_t)(aim_y + 50));

    // 中心点
    UICircleDraw(&center, "CH3", 2, 0, 0, 2,
                 (uint32_t)aim_x, (uint32_t)aim_y, 5);

    // 距离标记
    UICircleDraw(&range1, "CH4", 2, 1, 8, 1,
                 (uint32_t)aim_x, (uint32_t)aim_y, 100);
    UICircleDraw(&range2, "CH5", 2, 1, 8, 1,
                 (uint32_t)aim_x, (uint32_t)aim_y, 200);

    // 批量发送5个图形
    UIGraphRefresh(&referee_info->referee_id, 5,
                   h_line, v_line, center, range1, range2);
}
```

---

## 发送频率建议

| 场景 | 建议频率 |
|------|----------|
| 静态UI初始化 | 一次性 |
| 动态数值更新 | 10Hz |
| 实时瞄准辅助 | 30Hz |

---

## 相关链接

- [[referee_UI]] - UI绘制模块
- [[UILineDraw]] - 绘制直线
- [[UICircleDraw]] - 绘制圆形
- [[UICharRefresh]] - 字符串刷新
- [[RefereeSend]] - 裁判系统发送
- [[HOME]] - 返回主页
