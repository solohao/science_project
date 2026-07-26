# 通用三通道精液电化学检测电路

本项目为科研论文配套的**理论级** 3 通道电化学传感器读取电路，包含：

- 嘉立创 EDA 标准版原理图 `semen_sensor_3ch.json`
- Keil µVision 仿真工程 `Keil/semen_sensor_readout.uvprojx`
- 全速仿真演示视频 `simulation.mp4`

## 1. 指标与模块划分

采用通用 3 通道方案，可分别搭载不同酶电极/离子电极，默认示例：

- CH1：果糖（Fructose）
- CH2：葡萄糖（Glucose）
- CH3：锌离子（Zn²⁺）

原理图按 5 个虚线框分区绘制：

1. Sensor Interface（三电极 6P 排针）
2. Analog MUX（CD4051）
3. Potentiostat / TIA（LMP91000）
4. MCU（STM32F103C8T6）
5. Power & USB-UART（AMS1117-3.3 + CH340G）

## 2. 核心器件清单

| 位号 | 型号 | LCSC | 功能 |
|------|------|------|------|
| U1 | STM32F103C8T6 | C8734 | MCU / ADC / I2C / USART |
| U2 | LMP91000SDX/NOPB | C2651584 | 恒电位仪 + 跨阻放大 |
| U3 | CD4051BM96 | C21379 | 3 选 1 模拟开关 |
| U4 | AMS1117-3.3 | C6186 | 3.3 V LDO |
| U5 | CH340G | C14267 | USB-UART |
| U6 | ADR4525ARZ | C403698 | 2.5 V 基准源 |
| J1 | 1×6 弯针 2.54 mm | C56816 | 电极接口 |
| J2 | Micro-USB | C393940 | 供电/串口 |
| X1 | 8 MHz 晶振 | C57131 | STM32 HSE |
| X2 | 12 MHz 晶振 | C16369 | CH340G 晶振 |

被动件（0603 电容/电阻）均选用 JLC 常备库存型号。

## 3. 原理图打开方式

1. 登录 [嘉立创 EDA 标准版](https://lceda.cn/editor)。
2. 文件 → 打开 → 选择本仓库的 `semen_sensor_3ch.json`。
3. 所有器件均已按 LCSC 编号绑定 Symbol 与 Footprint，可直接生成 PCB/BOM。

> 若提示器件缺失，请先在“器件库”中搜索对应 LCSC 编号并确保已登录；符号与封装均来自 EasyEDA 公开 API，与 LCSC 库存对应。

## 4. 信号链路

```
WE1/WE2/WE3/RE/CE/GND （6P 排针）
        |
    CD4051 （PB0-PB2 选通）
        |
   LMP91000 WE 口
        |
   跨阻输出 VOUT → PA0 (ADC1_IN0)
        |
   STM32 采样 → 线性标定 → USART1 (PA9/PA10) → CH340G → USB
```

LMP91000 通过 I2C1（PB6/PB7）配置增益与工作模式；ADR4525 提供 2.5 V 基准。

## 5. Keil 仿真工程

- 工程文件：`Keil/semen_sensor_readout.uvprojx`
- 主程序：`Keil/Core/src/main.c`
- 目标器件：STM32F103C8
- 时钟：8 MHz HSE × 9 PLL = 72 MHz

### 仿真步骤

1. 用 Keil µVision5 打开 `semen_sensor_readout.uvprojx`。
2. 确保已安装 `Keil.STM32F1xx_DFP.2.4.1`（或更高）器件包。
3. 编译 → Debug（Use Simulator）。
4. 在 Peripherals → USART1 或 Debug (printf) Viewer 中观察串口输出。
5. 代码每 500 ms 切换一个通道，输出 CSV 格式：`CHx,ADC=...,VOUT=...,ISENS=...,CONC=...`

> 标定参数 `SLOPE[3]` 与 `OFFSET[3]` 为占位值，需用实际酶电极标定数据替换。

## 6. 全速仿真视频

`simulation.mp4` 用 Python 脚本 `simulation.py` 生成，帧率 10 fps、时长 30 s，未加速。

视频内容：

- 上排：三个通道的输入电流（nA）随时间变化。
- 下排：经 ADC + 线性标定后得到的浓度输出。
- 底部：模拟 USART 输出的 CSV 字符串。

运行 `python3 simulation.py` 可重新生成视频与日志 `simulation_log.csv`。

## 7. 文件清单

```
semen_sensor_3ch.json       # 嘉立创 EDA 原理图
Keil/                        # Keil µVision 工程
├── semen_sensor_readout.uvprojx
├── Core/src/main.c
├── Core/src/system_stm32f1xx.c
├── Startup/startup_stm32f10x_md.s
└── ...
simulation.py                # 仿真脚本
simulation.mp4               # 仿真演示视频
simulation_log.csv           # 仿真数据日志
build_lceda_schematic.py     # 原理图 JSON 生成脚本
easyeda_api.py               # EasyEDA 器件 API 封装
分析结论.md                   # 前期文献分析
```

## 8. 注意事项

- 本设计为**理论/论文级**方案，未做实物调试。
- 实际电极高、中、低浓度标定后，替换 `main.c` 中的 `SLOPE` 与 `OFFSET`。
- LMP91000 的 I2C 配置值需按最终酶电极要求微调（增益、偏压、工作模式）。
