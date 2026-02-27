# UIDelete

> UI图形删除函数

#函数 #裁判系统 #UI绘制

---

## 函数原型

```c
void UIDelete(referee_id_t *_id, uint8_t Del_Operate, uint8_t Del_Layer);
```

---

## 参数说明

| 参数 | 类型 | 说明 |
|------|------|------|
| `_id` | `referee_id_t*` | 机器人ID信息 |
| `Del_Operate` | `uint8_t` | 删除操作类型 |
| `Del_Layer` | `uint8_t` | 要删除的图层号 |

---

## 删除操作类型

| 值 | 操作 |
|----|------|
| 0 | 空操作 |
| 1 | 删除指定图层 |
| 2 | 删除所有图层 |

---

## 使用示例

```c
#include "referee_UI.h"

extern referee_info_t *referee_info;

// 清空所有UI
void Clear_All_UI(void) {
    UIDelete(&referee_info->referee_id, 2, 0);  // 删除所有图层
}

// 清空指定图层
void Clear_Layer(uint8_t layer) {
    UIDelete(&referee_info->referee_id, 1, layer);
}

// UI初始化流程
void UI_Init(void) {
    // 先清空所有旧UI
    Clear_All_UI();

    // 延时确保清除完成
    rt_thread_mdelay(100);

    // 重新绘制静态UI
    Draw_Static_UI();
}

// 场景切换时清除动态层
void On_Mode_Change(void) {
    // 只清除动态图层(层1和层2)
    UIDelete(&referee_info->referee_id, 1, 1);
    UIDelete(&referee_info->referee_id, 1, 2);

    // 保留静态UI(层0)
}
```

---

## 图层规划建议

| 图层 | 用途 | 刷新频率 |
|------|------|----------|
| 0 | 静态边框/标签 | 初始化一次 |
| 1 | 半动态状态 | 1-5Hz |
| 2 | 动态数值 | 10-30Hz |
| 3 | 瞄准辅助 | 30Hz+ |

---

## 相关链接

- [[referee_UI]] - UI绘制模块
- [[UIGraphRefresh]] - 图形刷新
- [[UICharRefresh]] - 字符串刷新
- [[RefereeInit]] - 裁判系统初始化
- [[HOME]] - 返回主页
