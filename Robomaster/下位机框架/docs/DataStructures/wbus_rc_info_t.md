# wbus_rc_info_t

> 遥控器数据结构

#数据结构 #遥控器 #WBUS

---

## 定义

```c
typedef struct {
    struct {
        int16_t ch1;   // 右摇杆X (左负右正)
        int16_t ch2;   // 右摇杆Y (下负上正)
        int16_t ch3;   // 左摇杆Y (下负上正)
        int16_t ch4;   // 左摇杆X (左负右正)

        int16_t SA;    // 拨片A
        int16_t SB;    // 拨片B
        int16_t SC;    // 拨片C
        int16_t SD;    // 拨片D
        int16_t SE;    // 拨片E
        int16_t SF;    // 拨片F
        int16_t SG;    // 拨片G
        int16_t SH;    // 拨片H

        int16_t LD;    // 左旋钮
        int16_t RD;    // 右旋钮
        int16_t LS;    // 左滑块
        int16_t RS;    // 右滑块
    } remote;
} wbus_rc_info_t;
```

---

## 数值范围

| 类型 | 范围 | 中值 |
|------|------|------|
| 摇杆 (ch1-ch4) | -660 ~ +660 | 0 |
| 二段拨片 | 0 / 1 | - |
| 三段拨片 | 0 / 1 / 2 | 1 |
| 旋钮/滑块 | -660 ~ +660 | 0 |

---

## 摇杆映射

```
    左摇杆              右摇杆
      ↑ch3              ↑ch2
      │                 │
  ←───┼───→ch4      ←───┼───→ch1
      │                 │
      ↓                 ↓
```

---

## 使用示例

```c
extern wbus_rc_info_t wbus_rc;

void Control(void) {
    // 读取摇杆
    float vx = wbus_rc.remote.ch2 * 0.002f;
    float vy = wbus_rc.remote.ch1 * 0.002f;

    // 检查拨片
    if (wbus_rc.remote.SA == 0) {
        // 安全模式
    }

    // 读取旋钮
    float trim = wbus_rc.remote.LD / 660.0f;
}
```

---

## 相关链接

- [[remoter_uart]] - 遥控器模块
- [[RemoteInit]] - 初始化函数
- [[HOME]] - 返回主页
