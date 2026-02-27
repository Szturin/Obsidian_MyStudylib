# UICharRefresh

> UI字符串刷新发送函数

#函数 #裁判系统 #UI绘制

---

## 函数原型

```c
void UICharRefresh(referee_id_t *_id, String_Data_t string_Data);
```

---

## 参数说明

| 参数 | 类型 | 说明 |
|------|------|------|
| `_id` | `referee_id_t*` | 机器人ID信息 |
| `string_Data` | `String_Data_t` | 字符串数据 |

---

## 与UIGraphRefresh区别

- `UIGraphRefresh`: 刷新图形(线/圆/矩形/数字)
- `UICharRefresh`: 专用于刷新字符串

---

## 使用示例

```c
#include "referee_UI.h"

extern referee_info_t *referee_info;

// 显示模式文字
void Show_Mode_Text(const char *text) {
    String_Data_t str;

    UICharDraw(&str, "TXT", 2, 0, 8, 20, 2,
               100, 1000, "%s", text);

    UICharRefresh(&referee_info->referee_id, str);
}

// 更新状态信息
void Update_Status_Display(void) {
    String_Data_t str;

    // 显示当前状态
    UICharDraw(&str, "STS", 2, 1, 2, 18, 2,
               50, 900, "STATUS:READY");

    UICharRefresh(&referee_info->referee_id, str);
}

// 显示警告信息
void Show_Warning(const char *warning) {
    String_Data_t str;

    UICharDraw(&str, "WRN", 2, 2, 1, 24, 3,  // 黄色大字
               800, 600, "WARNING:%s", warning);

    UICharRefresh(&referee_info->referee_id, str);
}

// 清除字符串（通过绘制空内容）
void Clear_Text(char *name) {
    String_Data_t str;

    UICharDraw(&str, name, 3, 0, 0, 0, 0,  // 操作类型3=删除
               0, 0, "");

    UICharRefresh(&referee_info->referee_id, str);
}
```

---

## 相关链接

- [[referee_UI]] - UI绘制模块
- [[UICharDraw]] - 绘制字符串
- [[UIGraphRefresh]] - 图形刷新
- [[referee_info_t]] - 裁判系统数据
- [[HOME]] - 返回主页
