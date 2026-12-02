# 板级产测工装（prod_test）

基于正点原子 DNESP32S3 V1.2（ESP32-S3 N16R8）的板级外设自检程序，
上电后逐项执行测试，每项给出 OK/FAIL，结束页显示汇总结果。

## 测试项（12 项）

| 测试项 | 说明 |
|---|---|
| LED | IO1 |
| 按键 | XL9555 扩展 IO（P1_4~P1_7） |
| 蜂鸣器 | XL9555 P0_3 |
| AT24C02 | I2C0，SDA=41 / SCL=42 |
| ADC | 电位器 IO8（ADC1_CH7） |
| AP3216C | 光/接近/红外，I2C0 |
| SD 卡 | SPI2，CS=GPIO2 |
| QMA6100P | 三轴加速度，I2C0 |
| 红外收发 | RMT，RX=IO2 / TX=IO8 |
| ES8388 | I2S 音频回环 |
| USB | TinyUSB |
| 摄像头 | OV2640，P2 接口 |

## 已知冲突与处理

- SD 卡 CS 与红外接收共用 GPIO2：SD 测试结束后必须调用
  `sd_spi_deinit()` 释放引脚，否则红外项收不到数据
- 电位器与红外发射共用 IO8（P3 跳线二选一）
- 摄像头 P2 与 OLED 接口二选一

## 编译与烧录

需要 ESP-IDF 5.5.4（v5.3.x 也可）：

    idf.py set-target esp32s3
    idf.py build
    idf.py -p COM5 flash monitor

也可以从仓库根目录用脚本：

    python build_project.py prod_test -p COM5 flash monitor

注意事项：
- 烧录前关闭串口助手，否则 CH340 端口被占用
- 摄像头 OV2640 需插在 P2 接口

## 依赖说明

LVGL 体积较大，未随仓库提供，请放入 `components/` 或按官方例程补齐；
`managed_components` 由 `idf_component.yml` 自动恢复。

## 说明

本项目基于正点原子官方 `36_bootloader` 例程二次开发：
测试流程整合、结果汇总、问题定位与修复为本人完成。

