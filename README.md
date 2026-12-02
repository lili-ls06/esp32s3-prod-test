# ESP32-S3 板级产测工装

基于正点原子 DNESP32S3 V1.2（ESP32-S3 N16R8）与 ESP-IDF 5.5.4，
对 12 项板载外设逐项自检并汇总 OK/FAIL。

## 测试项
LED、按键、蜂鸣器、AT24C02、ADC、AP3216C、SD 卡、QMA6100P、
红外收发、ES8388 音频回环、USB、摄像头。

## 说明
基于正点原子官方 BSP 例程二次开发，测试流程整合、结果汇总、
问题定位与修复为本人完成。修复过：SD 测试后未释放 GPIO2 导致
红外接收失效；RMT 测试按真实结果返回 OK/FAIL。

## 编译
ESP-IDF 5.5.4，进入 apps/prod_test：
idf.py set-target esp32s3
idf.py build
idf.py -p COMx flash monitor

## 第三方组件
LVGL 体积较大未入库；managed_components 由 idf_component.yml 自动恢复。
