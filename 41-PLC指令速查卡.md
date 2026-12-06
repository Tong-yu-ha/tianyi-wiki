# 41 · PLC 指令速查卡（S7-1200 写程序随身版）

> 用法：写 04 程序卡壳时查这里。梯形图/ST 两种写法都给。
> 收录标准：本项目真实用到的 + 面试常问的。

## 1. 触点类

| 指令 | 梯形图 | ST | 用途 | 示例 |
|---|---|---|---|---|
| 常开触点 | -| | I0.0 | 信号正常时导通 | I0.0 = 1 |
| 常闭触点 | -\|/\| | NOT I0.7 | 急停常闭 | NOT Estop |
| 上升沿 | -P | R_TRIG | 按钮单次触发 | resetEdge(CLK:=I0.5) |
| 下降沿 | -N | F_TRIG | 停机检测 | |

**R_TRIG 用法**（04 复位按钮同款）：
```
VAR resetEdge : R_TRIG; END_VAR
resetEdge(CLK := I0.5);   (* 每扫描调用 *)
IF resetEdge.Q THEN ... END_IF   (* Q 仅上升沿那一扫描周期为 1 *)
```

## 2. 定时器类（本项目 4 处全用 TON）

| 指令 | 用途 | 04 里的位置 |
|---|---|---|
| TON（接通延时） | 延时到动作 | 送料 500ms / 分拣 300ms |
| TOF（断开延时） | 信号消失后延时 | 未用（报警复位可用） |
| TP（脉冲） | 固定宽度脉冲 | 未用 |

**TON 标准写法**（防"定时器永远在跑"的错误）：
```pascal
feedTimer(IN := 1, PT := T#500ms);   (* 条件是 1 时计时 *)
IF feedTimer.Q THEN                   (* Q=计时到 *)
    feedTimer(IN := 0);               (* 用完必须复位 IN！ *)
    ...
END_IF
```
**常见错误**：IN 忘了复位 → 下次进入状态定时器直接 Q（跳步）。

## 3. 计数器

| 指令 | ST | 用途 |
|---|---|---|
| 加计数 | S7DUT_CU(count, CU:=脉冲, R:=复位) | 分拣计数（04 的 cnt） |
| 高速计数 | HSC向导 | 编码器（伺服版用） |

**计数写法**：
```pascal
counter: HSC;  (* 向导组态后引用 *)
(* 计满 50 件报警示例 *)
IF counter.Quality = 50 THEN alarm := 1; END_IF
```

## 4. 比较与赋值

| 功能 | ST | 梯形图 |
|---|---|---|
| 等于 | = := | CMP == |
| 大于 | > | CMP > |
| 小于 | < | CMP < |
| 范围 | 12# | |
| 赋值 | cls := 2; | MOVE |

## 5. 移动与转换

| 指令 | ST | 用途 |
|---|---|---|
| MOVE | out := in; | 字节/字传值 |
| TYPE_CONV | REAL_TO_INT(x) | 类型转换（视觉浮点→int） |
| MOVE_BLK | 块移动 | 批量（未用） |

## 6. 程序控制

| 指令 | ST | 用途 |
|---|---|---|
| CASE | CASE state OF ... END_CASE | **状态机核心**（04） |
| IF | IF a=1 AND b=1 THEN | 条件分支 |
| FOR/WHILE | 循环 | 批量处理（慎用，扫描周期） |
| GOTO | 跳转 | **禁止**（面试红线） |
| RETURN | 退出 FB | 子程序出口 |

## 7. 状态机标准骨架（04 提炼，背下来）

```pascal
CASE state OF
  0: (* 待料：复位所有 DO，等 I0.0 *)
     Q0.0:=0; Q0.1:=0; ...
     IF I0.0=1 AND I0.6=1 THEN state := 1; END_IF;
  1: (* 上料：动作+TON，超时跳报警 *)
     Q0.1 := 1;
     feedTimer(IN:=1, PT:=T#500ms);
     IF feedTimer.Q THEN state := 2; END_IF;
  6: (* 报警：独立通道，等复位上升沿 *)
     Q0.5 := 1;
     resetEdge(CLK := I0.5);
     IF resetEdge.Q THEN Q0.5 := 0; state := 0; END_IF;
END_CASE;
```
**三铁律**：① 每状态入口复位无关 DO ② TON 用完复位 IN ③ 报警状态独立处理不复用主流程。

## 8. 位操作（视觉结果解析用）

```
cls = 2#001  → cls AND 16#01 = 1 → 仓位 1
cls = 2#010  → cls AND 16#02 = 2 → 仓位 2
cls = 2#100  → cls AND 16#04 = 4 → 仓位 3
挡气缸选择：CASE cls OF 1: Q0.2:=1; 2: Q0.3:=1; 3: Q0.4:=1; END_CASE
```

## 9. 面试指令题三连

1. **TON vs TOF**：TON 信号在才计时（动作延时）；TOF 信号断才计时（撤离延时）
2. **R_TRIG 为什么要用**：按钮是电平信号，按住 3s 会触发 3 次逻辑——边沿触发保证一次
3. **GOTO 为什么禁**：跳转破坏状态可追溯性，排故时程序执行路径不可预测
