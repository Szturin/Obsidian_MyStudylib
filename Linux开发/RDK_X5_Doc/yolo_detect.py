#!/usr/bin/env python3
"""
RDK X5 YOLO 目标检测 — BPU 推理 + CamBridge 图传

从 PC 摄像头获取画面 -> BPU 推理 YOLO 检测 -> 标注结果回传浏览器

用法:
    python3 yolo_detect.py                                # 自动查找模型和摄像头
    python3 yolo_detect.py --model /path/to/yolov5.bin    # 指定模型
    python3 yolo_detect.py --cam-url http://pc:9200/video # 指定摄像头 URL
    python3 yolo_detect.py 192.168.1.100                  # 指定 PC IP

查看结果:
    浏览器打开 http://rdkx5-nexus.local:8080

前置条件:
    - PC 端已运行 cam_server.py
    - 板端已有 YOLOv5/v8 BPU 模型 (.bin)
    - hobot_dnn 已安装 (板端预装)

依赖:
    hobot_dnn, opencv-python, numpy (板端预装)
"""

import argparse
import colorsys
import json
import logging
import os
import socket
import sys
import threading
import time
from http.server import HTTPServer, BaseHTTPRequestHandler
from typing import Dict, List, Optional, Tuple

import cv2
import numpy as np

try:
    from hobot_dnn import pyeasy_dnn as dnn
except ImportError:
    print("错误: hobot_dnn 未安装，此脚本需要在 RDK X5 板端运行")
    sys.exit(1)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger("yolo")


# ============================================================
#  COCO 80 类标签
# ============================================================

COCO_LABELS = [
    "person", "bicycle", "car", "motorcycle", "airplane", "bus", "train",
    "truck", "boat", "traffic light", "fire hydrant", "stop sign",
    "parking meter", "bench", "bird", "cat", "dog", "horse", "sheep",
    "cow", "elephant", "bear", "zebra", "giraffe", "backpack", "umbrella",
    "handbag", "tie", "suitcase", "frisbee", "skis", "snowboard",
    "sports ball", "kite", "baseball bat", "baseball glove", "skateboard",
    "surfboard", "tennis racket", "bottle", "wine glass", "cup", "fork",
    "knife", "spoon", "bowl", "banana", "apple", "sandwich", "orange",
    "broccoli", "carrot", "hot dog", "pizza", "donut", "cake", "chair",
    "couch", "potted plant", "bed", "dining table", "toilet", "tv",
    "laptop", "mouse", "remote", "keyboard", "cell phone", "microwave",
    "oven", "toaster", "sink", "refrigerator", "book", "clock", "vase",
    "scissors", "teddy bear", "hair drier", "toothbrush",
]


def _gen_colors(n: int) -> List[Tuple[int, int, int]]:
    """为每个类别生成固定的 BGR 颜色。"""
    colors = []
    for i in range(n):
        h = i / n
        r, g, b = colorsys.hsv_to_rgb(h, 0.8, 0.95)
        colors.append((int(b * 255), int(g * 255), int(r * 255)))
    return colors


COLORS = _gen_colors(len(COCO_LABELS))

# 模型搜索路径
MODEL_SEARCH_DIRS = [
    os.path.expanduser("~/Robo_X5_Project/yolo/models"),
    os.path.expanduser("~/models"),
    "/opt/tros/humble/lib/dnn_node_example/config",
    "/opt/hobot/model/rdkx5",
]


# ============================================================
#  PC 摄像头发现
# ============================================================

DEFAULT_CAM_PORT = 9200


def discover_camera(port: int = DEFAULT_CAM_PORT,
                    timeout: float = 10) -> Optional[str]:
    """发现 PC 摄像头服务。

    双层策略:
        1. UDP 广播监听 (快速，可能被防火墙拦截)
        2. 子网 TCP 端口扫描 (可靠)

    Args:
        port: cam_server 端口。
        timeout: 总超时时间 (秒)。

    Returns:
        MJPEG 流 URL，未找到返回 None。
    """
    local_ip = _get_local_ip()
    if not local_ip:
        log.warning("无法获取本机 IP")
        return None
    log.info("本机 IP: %s", local_ip)

    # UDP 广播监听
    url = _udp_listen(port, timeout=min(2, timeout))
    if url:
        return url

    # 子网 TCP 扫描
    subnet = ".".join(local_ip.split(".")[:3])
    log.info("扫描子网 %s.0/24 端口 %d ...", subnet, port)
    return _tcp_scan(subnet, port, timeout=timeout - 2)


def _get_local_ip() -> Optional[str]:
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return None


def _udp_listen(port: int, timeout: float = 2) -> Optional[str]:
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        sock.settimeout(timeout)
        sock.bind(("", port + 1))
        data, addr = sock.recvfrom(1024)
        sock.close()
        if b"cam_server" in data:
            url = f"http://{addr[0]}:{port}/video"
            log.info("UDP 发现: %s", url)
            return url
    except Exception:
        pass
    return None


def _tcp_scan(subnet: str, port: int, timeout: float = 8) -> Optional[str]:
    found = []
    lock = threading.Lock()

    def probe(ip):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.3)
            if s.connect_ex((ip, port)) == 0:
                with lock:
                    found.append(ip)
            s.close()
        except Exception:
            pass

    threads = []
    for i in range(1, 255):
        t = threading.Thread(target=probe, args=(f"{subnet}.{i}",), daemon=True)
        t.start()
        threads.append(t)

    deadline = time.time() + timeout
    for t in threads:
        remaining = max(0.01, deadline - time.time())
        t.join(timeout=remaining)
        if found:
            break

    if found:
        url = f"http://{found[0]}:{port}/video"
        log.info("TCP 发现: %s", url)
        return url
    return None


# ============================================================
#  YOLO 检测器 (BPU 推理)
# ============================================================

class YOLODetector:
    """BPU YOLO 目标检测器。

    加载 D-Robotics BPU 编译的 YOLO 模型 (.bin)，
    支持 YOLOv5 (带 obj_conf) 和 YOLOv8 (无 obj_conf) 输出格式自动识别。

    Args:
        model_path: BPU 模型文件路径。
        conf_threshold: 置信度阈值。
        nms_threshold: NMS IoU 阈值。
        labels: 类别名称列表。
    """

    def __init__(
        self,
        model_path: str,
        conf_threshold: float = 0.5,
        nms_threshold: float = 0.45,
        labels: Optional[List[str]] = None,
    ):
        self.conf_threshold = conf_threshold
        self.nms_threshold = nms_threshold
        self.labels = labels or COCO_LABELS

        log.info("加载模型: %s", model_path)
        self._models = dnn.load(model_path)
        self._model = self._models[0]

        # 解析模型输入属性
        inp = self._model.inputs[0]
        h, w = inp.properties.shape[2], inp.properties.shape[3]
        self.input_h = h
        self.input_w = w
        self._input_type = inp.properties.tensorType

        log.info("模型输入: %dx%d, type=%s", w, h, self._input_type)
        log.info("模型输出: %d 个张量", len(self._model.outputs))
        for i, out in enumerate(self._model.outputs):
            log.info("  output[%d] shape=%s", i, out.properties.shape)

    def detect(self, frame: np.ndarray) -> List[Dict]:
        """对单帧执行目标检测。

        Args:
            frame: BGR 图像 (OpenCV)。

        Returns:
            检测结果列表，每个元素包含:
            - bbox: [x1, y1, x2, y2] 原图像素坐标
            - confidence: 置信度
            - class_id: 类别 ID
            - label: 类别名称
        """
        h_orig, w_orig = frame.shape[:2]

        # 预处理
        img, ratio, pad = self._preprocess(frame)

        # BPU 推理
        outputs = self._model.forward(img)

        # 解码输出
        raw = self._decode(outputs)
        if len(raw) == 0:
            return []

        # NMS
        kept = self._nms(raw)

        # 映射回原图坐标
        results = []
        for x1, y1, x2, y2, conf, cls_id in kept:
            x1 = (x1 - pad[0]) / ratio
            y1 = (y1 - pad[1]) / ratio
            x2 = (x2 - pad[0]) / ratio
            y2 = (y2 - pad[1]) / ratio
            x1 = max(0, min(int(x1), w_orig))
            y1 = max(0, min(int(y1), h_orig))
            x2 = max(0, min(int(x2), w_orig))
            y2 = max(0, min(int(y2), h_orig))

            cid = int(cls_id)
            label = self.labels[cid] if cid < len(self.labels) else f"cls_{cid}"
            results.append({
                "bbox": [x1, y1, x2, y2],
                "confidence": float(conf),
                "class_id": cid,
                "label": label,
            })

        return results

    # ---------- 预处理 ----------

    def _preprocess(self, frame: np.ndarray):
        """Letterbox 等比缩放 + 灰色填充。

        Returns:
            (padded_img, ratio, (pad_x, pad_y))
        """
        h, w = frame.shape[:2]
        ratio = min(self.input_w / w, self.input_h / h)
        new_w = int(w * ratio)
        new_h = int(h * ratio)

        resized = cv2.resize(frame, (new_w, new_h))

        canvas = np.full((self.input_h, self.input_w, 3), 128, dtype=np.uint8)
        pad_x = (self.input_w - new_w) // 2
        pad_y = (self.input_h - new_h) // 2
        canvas[pad_y:pad_y + new_h, pad_x:pad_x + new_w] = resized

        # 如果模型需要 NV12 输入，进行转换
        if "NV12" in str(self._input_type):
            canvas = self._bgr_to_nv12(canvas)

        return canvas, ratio, (pad_x, pad_y)

    @staticmethod
    def _bgr_to_nv12(bgr: np.ndarray) -> np.ndarray:
        """BGR 转 NV12 格式。"""
        h, w = bgr.shape[:2]
        yuv_i420 = cv2.cvtColor(bgr, cv2.COLOR_BGR2YUV_I420)
        y = yuv_i420[:h, :]
        u = yuv_i420[h:h + h // 4].reshape(h // 2, w // 2)
        v = yuv_i420[h + h // 4:].reshape(h // 2, w // 2)
        uv = np.zeros((h // 2, w), dtype=np.uint8)
        uv[:, 0::2] = u
        uv[:, 1::2] = v
        nv12 = np.concatenate([y, uv], axis=0)
        return nv12

    # ---------- 输出解码 ----------

    def _decode(self, outputs) -> np.ndarray:
        """解码 BPU 模型输出为统一格式。

        自动识别 YOLOv5 (5+C) / YOLOv8 (4+C) 输出格式。

        Returns:
            [N, 6] array: (x1, y1, x2, y2, confidence, class_id)
        """
        bufs = []
        for out in outputs:
            b = out.buffer
            if isinstance(b, np.ndarray):
                bufs.append(b)
        if not bufs:
            return np.zeros((0, 6), dtype=np.float32)

        if len(bufs) == 1:
            return self._decode_single(bufs[0])
        else:
            return self._decode_multi(bufs)

    def _decode_single(self, buf: np.ndarray) -> np.ndarray:
        """单输出张量解码。"""
        buf = buf.squeeze()
        if buf.ndim < 2:
            return np.zeros((0, 6), dtype=np.float32)

        # 保证 shape = [N, C] (N=检测数量, C=属性数)
        if buf.shape[0] < buf.shape[1]:
            buf = buf.T

        n_cols = buf.shape[1]
        n_classes = len(self.labels)

        # YOLOv5: [cx, cy, w, h, obj_conf, cls0, cls1, ...]  -> 5 + n_classes
        # YOLOv8: [cx, cy, w, h, cls0, cls1, ...]             -> 4 + n_classes
        if n_cols == 5 + n_classes:
            return self._decode_v5(buf, n_classes)
        elif n_cols == 4 + n_classes:
            return self._decode_v8(buf, n_classes)
        else:
            # 尝试推断: 如果列数 > 85，可能 n_classes 不是 80
            inferred_nc = n_cols - 5
            if inferred_nc > 0:
                log.debug("推断输出格式: 5+%d (YOLOv5风格)", inferred_nc)
                return self._decode_v5(buf, inferred_nc)
            inferred_nc = n_cols - 4
            if inferred_nc > 0:
                log.debug("推断输出格式: 4+%d (YOLOv8风格)", inferred_nc)
                return self._decode_v8(buf, inferred_nc)
            log.warning("无法识别输出格式: shape=%s", buf.shape)
            return np.zeros((0, 6), dtype=np.float32)

    def _decode_v5(self, buf: np.ndarray, n_classes: int) -> np.ndarray:
        """YOLOv5 格式: [cx, cy, w, h, obj_conf, cls_scores...]"""
        cx, cy, w, h = buf[:, 0], buf[:, 1], buf[:, 2], buf[:, 3]
        obj_conf = buf[:, 4]
        cls_scores = buf[:, 5:5 + n_classes]

        cls_ids = np.argmax(cls_scores, axis=1)
        cls_confs = np.max(cls_scores, axis=1)
        confs = obj_conf * cls_confs

        mask = confs > self.conf_threshold
        if not np.any(mask):
            return np.zeros((0, 6), dtype=np.float32)

        cx, cy, w, h = cx[mask], cy[mask], w[mask], h[mask]
        confs, cls_ids = confs[mask], cls_ids[mask]

        x1 = cx - w / 2
        y1 = cy - h / 2
        x2 = cx + w / 2
        y2 = cy + h / 2
        return np.stack([x1, y1, x2, y2, confs, cls_ids.astype(np.float32)], axis=1)

    def _decode_v8(self, buf: np.ndarray, n_classes: int) -> np.ndarray:
        """YOLOv8 格式: [cx, cy, w, h, cls_scores...] (无 obj_conf)"""
        cx, cy, w, h = buf[:, 0], buf[:, 1], buf[:, 2], buf[:, 3]
        cls_scores = buf[:, 4:4 + n_classes]

        cls_ids = np.argmax(cls_scores, axis=1)
        confs = np.max(cls_scores, axis=1)

        mask = confs > self.conf_threshold
        if not np.any(mask):
            return np.zeros((0, 6), dtype=np.float32)

        cx, cy, w, h = cx[mask], cy[mask], w[mask], h[mask]
        confs, cls_ids = confs[mask], cls_ids[mask]

        x1 = cx - w / 2
        y1 = cy - h / 2
        x2 = cx + w / 2
        y2 = cy + h / 2
        return np.stack([x1, y1, x2, y2, confs, cls_ids.astype(np.float32)], axis=1)

    def _decode_multi(self, bufs: List[np.ndarray]) -> np.ndarray:
        """多输出张量解码 (3 个检测头)。"""
        all_dets = []
        for buf in bufs:
            buf = buf.squeeze()
            if buf.ndim >= 2:
                flat = buf.reshape(-1, buf.shape[-1])
                dets = self._decode_single(flat)
                if len(dets) > 0:
                    all_dets.append(dets)
        if not all_dets:
            return np.zeros((0, 6), dtype=np.float32)
        return np.concatenate(all_dets, axis=0)

    # ---------- NMS ----------

    def _nms(self, dets: np.ndarray) -> np.ndarray:
        """非极大值抑制 (per-class)。"""
        if len(dets) == 0:
            return dets

        x1, y1, x2, y2 = dets[:, 0], dets[:, 1], dets[:, 2], dets[:, 3]
        scores = dets[:, 4]
        areas = (x2 - x1) * (y2 - y1)
        order = scores.argsort()[::-1]

        keep = []
        while len(order) > 0:
            i = order[0]
            keep.append(i)
            if len(order) == 1:
                break

            xx1 = np.maximum(x1[i], x1[order[1:]])
            yy1 = np.maximum(y1[i], y1[order[1:]])
            xx2 = np.minimum(x2[i], x2[order[1:]])
            yy2 = np.minimum(y2[i], y2[order[1:]])

            inter = np.maximum(0, xx2 - xx1) * np.maximum(0, yy2 - yy1)
            iou = inter / (areas[i] + areas[order[1:]] - inter + 1e-6)

            inds = np.where(iou <= self.nms_threshold)[0]
            order = order[inds + 1]

        return dets[keep]


# ============================================================
#  可视化
# ============================================================

def draw_detections(frame: np.ndarray, detections: List[Dict]) -> np.ndarray:
    """在图像上绘制检测框和标签。"""
    for det in detections:
        x1, y1, x2, y2 = det["bbox"]
        conf = det["confidence"]
        label = det["label"]
        cid = det["class_id"]
        color = COLORS[cid % len(COLORS)]

        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)

        text = f"{label} {conf:.2f}"
        (tw, th), baseline = cv2.getTextSize(
            text, cv2.FONT_HERSHEY_SIMPLEX, 0.55, 1)
        cv2.rectangle(frame, (x1, y1 - th - 8), (x1 + tw + 4, y1), color, -1)
        cv2.putText(frame, text, (x1 + 2, y1 - 4),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1,
                    cv2.LINE_AA)

    return frame


# ============================================================
#  系统监控 (复用 remote_infer.py 设计)
# ============================================================

class SystemMonitor:
    """RDK X5 系统状态采集 (sysfs/procfs，零外部依赖)。"""

    def __init__(self, interval: float = 1.0):
        self._interval = interval
        self._stats: Dict = {}
        self._lock = threading.Lock()
        self._prev_cpu = None
        self._running = False

    def start(self):
        self._running = True
        t = threading.Thread(target=self._loop, daemon=True)
        t.start()

    def stop(self):
        self._running = False

    def get(self) -> Dict:
        with self._lock:
            return dict(self._stats)

    def _loop(self):
        while self._running:
            try:
                s = {}
                s["cpu_temp"] = self._read_thermal(1)
                s["ddr_temp"] = self._read_thermal(0)
                s["cpu_freq"] = self._read_cpu_freq()
                s["cpu_usage"] = self._calc_cpu_usage()
                s["mem_total"], s["mem_used"], s["mem_avail"] = self._read_mem()
                s["load_1m"], s["load_5m"] = self._read_load()
                with self._lock:
                    self._stats = s
            except Exception:
                pass
            time.sleep(self._interval)

    @staticmethod
    def _read_thermal(zone: int) -> float:
        try:
            with open(f"/sys/class/thermal/thermal_zone{zone}/temp") as f:
                return round(int(f.read().strip()) / 1000, 1)
        except Exception:
            return -1

    @staticmethod
    def _read_cpu_freq() -> int:
        try:
            with open(
                "/sys/devices/system/cpu/cpu0/cpufreq/scaling_cur_freq"
            ) as f:
                return int(f.read().strip()) // 1000
        except Exception:
            return -1

    def _calc_cpu_usage(self) -> float:
        try:
            with open("/proc/stat") as f:
                parts = f.readline().split()
            vals = [int(x) for x in parts[1:8]]
            total = sum(vals)
            idle = vals[3] + vals[4]
            if self._prev_cpu:
                dt = total - self._prev_cpu[0]
                di = idle - self._prev_cpu[1]
                usage = ((dt - di) / dt * 100) if dt > 0 else 0
            else:
                usage = 0
            self._prev_cpu = (total, idle)
            return round(usage, 1)
        except Exception:
            return -1

    @staticmethod
    def _read_mem():
        try:
            info = {}
            with open("/proc/meminfo") as f:
                for line in f:
                    parts = line.split()
                    key = parts[0].rstrip(":")
                    if key in ("MemTotal", "MemAvailable"):
                        info[key] = int(parts[1])
            total = info.get("MemTotal", 0) // 1024
            avail = info.get("MemAvailable", 0) // 1024
            return total, total - avail, avail
        except Exception:
            return -1, -1, -1

    @staticmethod
    def _read_load():
        try:
            with open("/proc/loadavg") as f:
                parts = f.read().split()
            return float(parts[0]), float(parts[1])
        except Exception:
            return -1, -1


# ============================================================
#  MJPEG 结果回传 + 监控面板
# ============================================================

class ResultStreamer:
    """MJPEG 回传服务 + HTML 监控仪表盘。

    端点:
        /         首页 (视频 + 实时面板)
        /video    MJPEG 流
        /snapshot 单帧 JPEG
        /status   JSON 状态
    """

    def __init__(self, port: int = 8080, quality: int = 70,
                 monitor: Optional[SystemMonitor] = None):
        self.port = port
        self.quality = quality
        self.monitor = monitor
        self._frame: Optional[bytes] = None
        self._lock = threading.Lock()
        self.fps = 0.0
        self.avg_fps = 0.0
        self.frame_count = 0
        self.det_count = 0

    def start(self):
        ref = self

        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                if self.path == "/video":
                    self._stream()
                elif self.path == "/snapshot":
                    self._snap()
                elif self.path == "/status":
                    self._status()
                else:
                    self._index()

            def _stream(self):
                self.send_response(200)
                self.send_header(
                    "Content-Type",
                    "multipart/x-mixed-replace; boundary=frame")
                self.send_header("Cache-Control", "no-cache")
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()
                try:
                    while True:
                        with ref._lock:
                            data = ref._frame
                        if data:
                            self.wfile.write(b"--frame\r\n")
                            self.wfile.write(b"Content-Type: image/jpeg\r\n")
                            self.wfile.write(
                                f"Content-Length: {len(data)}\r\n\r\n".encode())
                            self.wfile.write(data)
                            self.wfile.write(b"\r\n")
                        time.sleep(0.03)
                except (BrokenPipeError, ConnectionResetError, OSError):
                    pass

            def _snap(self):
                with ref._lock:
                    data = ref._frame
                if not data:
                    self.send_error(503, "No frame")
                    return
                self.send_response(200)
                self.send_header("Content-Type", "image/jpeg")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

            def _status(self):
                payload = {
                    "inference": {
                        "fps": round(ref.fps, 1),
                        "avg_fps": round(ref.avg_fps, 1),
                        "frames": ref.frame_count,
                        "detections": ref.det_count,
                    }
                }
                if ref.monitor:
                    payload["system"] = ref.monitor.get()
                body = json.dumps(payload, indent=2).encode()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Cache-Control", "no-cache")
                self.send_header("Access-Control-Allow-Origin", "*")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def _index(self):
                host = self.headers.get("Host", f"localhost:{ref.port}")
                html = _dashboard_html(host)
                body = html.encode()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, fmt, *args):
                pass

        class Threaded(HTTPServer):
            allow_reuse_address = True

            def process_request(self, req, addr):
                t = threading.Thread(
                    target=self._do, args=(req, addr), daemon=True)
                t.start()

            def _do(self, req, addr):
                try:
                    self.finish_request(req, addr)
                except Exception:
                    pass
                finally:
                    self.shutdown_request(req)

        srv = Threaded(("0.0.0.0", self.port), Handler)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        log.info("结果回传: http://0.0.0.0:%d", self.port)

    def update(self, frame: np.ndarray):
        _, jpg = cv2.imencode(
            ".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, self.quality])
        with self._lock:
            self._frame = jpg.tobytes()


def _dashboard_html(host: str) -> str:
    """YOLO 检测仪表盘 HTML。"""
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<title>RDK X5 YOLO Detection</title>
<style>
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{
  font-family: 'Cascadia Code','Fira Code','Consolas',monospace;
  background:#0d1117; color:#c9d1d9;
  display:flex; flex-direction:column; align-items:center;
  min-height:100vh; padding:16px;
}}
h1 {{ color:#58a6ff; font-size:1.4em; margin-bottom:12px;
     text-shadow:0 0 20px rgba(88,166,255,0.3); }}
.ct {{ display:flex; flex-wrap:wrap; justify-content:center;
      gap:16px; max-width:1200px; width:100%; }}
.vb {{ flex:1 1 640px; max-width:720px;
      background:#161b22; border:1px solid #30363d;
      border-radius:12px; overflow:hidden; }}
.vb img {{ width:100%; display:block; }}
.pn {{ flex:0 0 280px; background:#161b22; border:1px solid #30363d;
      border-radius:12px; padding:16px; }}
.pn h2 {{ color:#58a6ff; font-size:1em; margin-bottom:12px;
         border-bottom:1px solid #21262d; padding-bottom:8px; }}
.m {{ display:flex; justify-content:space-between; align-items:center;
     padding:8px 0; border-bottom:1px solid #21262d; }}
.m:last-child {{ border-bottom:none; }}
.ml {{ color:#8b949e; font-size:0.85em; }}
.mv {{ font-size:1.1em; font-weight:bold; font-variant-numeric:tabular-nums; }}
.fps {{ color:#3fb950; }}
.tmp {{ color:#f0883e; }}
.mem {{ color:#bc8cff; }}
.cpu {{ color:#79c0ff; }}
.det {{ color:#f778ba; }}
.bar {{ width:100%; height:6px; background:#21262d;
       border-radius:3px; margin-top:4px; }}
.bf {{ height:100%; border-radius:3px; transition:width 0.5s ease; }}
.bc .bf {{ background:linear-gradient(90deg,#238636,#f0883e); }}
.bm .bf {{ background:linear-gradient(90deg,#8957e5,#f778ba); }}
.bt .bf {{ background:linear-gradient(90deg,#3fb950,#f85149); }}
.sc {{ margin-bottom:16px; }}
.ft {{ color:#484f58; font-size:0.75em; margin-top:16px; text-align:center; }}
.ft a {{ color:#58a6ff; }}
</style></head><body>
<h1>RDK X5 YOLO Detection</h1>
<div class="ct">
  <div class="vb"><img src="/video" alt="yolo stream"></div>
  <div class="pn">
    <div class="sc"><h2>Inference</h2>
      <div class="m"><span class="ml">BPU FPS</span>
        <span class="mv fps" id="fps">--</span></div>
      <div class="m"><span class="ml">Avg FPS</span>
        <span class="mv fps" id="afps">--</span></div>
      <div class="m"><span class="ml">Detections</span>
        <span class="mv det" id="det">--</span></div>
      <div class="m"><span class="ml">Frames</span>
        <span class="mv" id="frm" style="color:#c9d1d9">--</span></div>
    </div>
    <div class="sc"><h2>CPU</h2>
      <div class="m"><span class="ml">Usage</span>
        <span class="mv cpu" id="cu">--</span></div>
      <div class="bar bc"><div class="bf" id="bcu" style="width:0%"></div></div>
      <div class="m"><span class="ml">Freq</span>
        <span class="mv cpu" id="cf">--</span></div>
      <div class="m"><span class="ml">Load</span>
        <span class="mv" id="ld" style="color:#d2a8ff">--</span></div>
    </div>
    <div class="sc"><h2>Temperature</h2>
      <div class="m"><span class="ml">CPU</span>
        <span class="mv tmp" id="ct">--</span></div>
      <div class="bar bt"><div class="bf" id="bct" style="width:0%"></div></div>
      <div class="m"><span class="ml">DDR</span>
        <span class="mv tmp" id="dt">--</span></div>
    </div>
    <div class="sc"><h2>Memory</h2>
      <div class="m"><span class="ml">Used / Total</span>
        <span class="mv mem" id="mi">--</span></div>
      <div class="bar bm"><div class="bf" id="bmi" style="width:0%"></div></div>
    </div>
  </div>
</div>
<div class="ft">
  PC Camera &rarr; BPU YOLO &rarr; MJPEG &rarr; Browser &nbsp;|&nbsp;
  <a href="/video">/video</a> &nbsp; <a href="/status">/status</a>
</div>
<script>
async function r(){{
  try{{
    const d=await(await fetch('/status')).json();
    const i=d.inference||{{}},s=d.system||{{}};
    document.getElementById('fps').textContent=(i.fps||0).toFixed(1);
    document.getElementById('afps').textContent=(i.avg_fps||0).toFixed(1);
    document.getElementById('det').textContent=i.detections||0;
    document.getElementById('frm').textContent=(i.frames||0).toLocaleString();
    const cu=s.cpu_usage||0;
    document.getElementById('cu').textContent=cu.toFixed(1)+'%';
    document.getElementById('bcu').style.width=Math.min(cu,100)+'%';
    document.getElementById('cf').textContent=(s.cpu_freq||0)+' MHz';
    document.getElementById('ld').textContent=
      (s.load_1m||0).toFixed(2)+' / '+(s.load_5m||0).toFixed(2);
    const ct=s.cpu_temp||0;
    document.getElementById('ct').textContent=ct.toFixed(1)+' C';
    document.getElementById('bct').style.width=Math.min(ct/85*100,100)+'%';
    document.getElementById('dt').textContent=(s.ddr_temp||0).toFixed(1)+' C';
    const mt=s.mem_total||0,mu=s.mem_used||0;
    document.getElementById('mi').textContent=mu+' / '+mt+' MB';
    document.getElementById('bmi').style.width=
      (mt>0?(mu/mt*100):0).toFixed(1)+'%';
  }}catch(e){{}}
}}
setInterval(r,1000);r();
</script></body></html>"""


# ============================================================
#  模型查找
# ============================================================

def find_model(user_path: Optional[str] = None) -> Optional[str]:
    """查找可用的 YOLO BPU 模型。

    Args:
        user_path: 用户指定路径，优先使用。

    Returns:
        模型文件绝对路径，未找到返回 None。
    """
    if user_path:
        p = os.path.expanduser(user_path)
        if os.path.isfile(p):
            return p
        log.error("模型不存在: %s", p)
        return None

    for d in MODEL_SEARCH_DIRS:
        if not os.path.isdir(d):
            continue
        for f in sorted(os.listdir(d)):
            if f.endswith(".bin") and "yolo" in f.lower():
                path = os.path.join(d, f)
                log.info("自动发现模型: %s", path)
                return path

    return None


def get_board_ip() -> str:
    """获取板子局域网 IP。"""
    try:
        import subprocess
        out = subprocess.check_output(
            ["ip", "-4", "addr"], text=True, timeout=3)
        for line in out.splitlines():
            line = line.strip()
            if line.startswith("inet ") and "127." not in line:
                return line.split()[1].split("/")[0]
    except Exception:
        pass
    ip = _get_local_ip()
    return ip or "unknown"


# ============================================================
#  主函数
# ============================================================

def main():
    parser = argparse.ArgumentParser(
        description="RDK X5 YOLO 目标检测 (BPU + CamBridge)")
    parser.add_argument("host", nargs="?", default=None,
                        help="PC IP (留空自动发现)")
    parser.add_argument("--model", "-m",
                        help="BPU 模型路径 (.bin)")
    parser.add_argument("--conf", "-c", type=float, default=0.5,
                        help="置信度阈值 (默认 0.5)")
    parser.add_argument("--nms", type=float, default=0.45,
                        help="NMS IoU 阈值 (默认 0.45)")
    parser.add_argument("--cam-url",
                        help="直接指定摄像头流 URL")
    parser.add_argument("--cam-port", type=int, default=DEFAULT_CAM_PORT,
                        help="cam_server 端口 (默认 9200)")
    parser.add_argument("--port", "-p", type=int, default=8080,
                        help="结果回传端口 (默认 8080)")
    parser.add_argument("--quality", "-q", type=int, default=70,
                        help="JPEG 质量 (默认 70)")
    parser.add_argument("--labels",
                        help="自定义标签文件 (每行一个类名)")
    parser.add_argument("--no-stream", action="store_true",
                        help="不开启结果回传")
    parser.add_argument("--headless", action="store_true",
                        help="无显示器模式 (SSH 远程自动开启)")
    args = parser.parse_args()

    # SSH 远程自动 headless
    if not args.headless and not os.environ.get("DISPLAY"):
        args.headless = True
        log.info("未检测到显示器，自动 headless")

    # ----- 1. 查找模型 -----
    model_path = find_model(args.model)
    if not model_path:
        log.error("未找到 YOLO 模型!")
        log.error("搜索路径: %s", MODEL_SEARCH_DIRS)
        print()
        print("请通过以下方式获取模型:")
        print("  1. 从 D-Robotics ModelZoo 下载 YOLO BPU 模型")
        print("  2. 放置到 ~/Robo_X5_Project/yolo/models/ 目录")
        print("  3. 或使用 --model 参数指定路径")
        print()
        print("参考:")
        print("  https://developer.d-robotics.cc/rdk_doc/")
        sys.exit(1)

    # ----- 2. 加载标签 -----
    labels = COCO_LABELS
    if args.labels and os.path.isfile(args.labels):
        with open(args.labels) as f:
            labels = [line.strip() for line in f if line.strip()]
        log.info("自定义标签: %d 类", len(labels))

    # ----- 3. 初始化检测器 -----
    detector = YOLODetector(
        model_path=model_path,
        conf_threshold=args.conf,
        nms_threshold=args.nms,
        labels=labels,
    )

    # ----- 4. 连接摄像头 -----
    if args.cam_url:
        cam_url = args.cam_url
    elif args.host:
        cam_url = f"http://{args.host}:{args.cam_port}/video"
    else:
        log.info("搜索 PC 摄像头...")
        cam_url = discover_camera(port=args.cam_port, timeout=15)
        if not cam_url:
            log.error("未找到 PC 摄像头，请确认 cam_server.py 已启动")
            log.error("或使用: python3 yolo_detect.py <PC-IP>")
            sys.exit(1)

    log.info("连接: %s", cam_url)
    cap = cv2.VideoCapture(cam_url)
    if not cap.isOpened():
        log.error("无法打开视频流: %s", cam_url)
        sys.exit(1)
    log.info("摄像头已连接")

    # ----- 5. 启动监控 + 回传 -----
    monitor = SystemMonitor(interval=1.0)
    monitor.start()

    streamer = None
    if not args.no_stream:
        streamer = ResultStreamer(
            port=args.port, quality=args.quality, monitor=monitor)
        streamer.start()

    board_ip = get_board_ip()
    print()
    print("=" * 52)
    print("  RDK X5 YOLO Detection")
    print(f"  Model:  {os.path.basename(model_path)}")
    print(f"  Labels: {len(labels)} classes")
    print(f"  Camera: {cam_url}")
    if streamer:
        print(f"  Stream: http://{board_ip}:{args.port}")
    print(f"  Conf:   {args.conf}  NMS: {args.nms}")
    print("=" * 52)
    print("Press Ctrl+C to stop")
    print()

    # ----- 6. 推理循环 -----
    frame_count = 0
    fps_history = []
    t_start = time.time()

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                log.warning("读帧失败，重连...")
                cap.release()
                time.sleep(1)
                cap = cv2.VideoCapture(cam_url)
                continue

            t0 = time.time()
            detections = detector.detect(frame)
            t1 = time.time()

            annotated = draw_detections(frame, detections)

            fps = 1.0 / (t1 - t0) if (t1 - t0) > 0 else 0
            fps_history.append(fps)
            frame_count += 1
            avg_fps = sum(fps_history[-60:]) / min(len(fps_history), 60)

            if streamer:
                streamer.fps = fps
                streamer.avg_fps = avg_fps
                streamer.frame_count = frame_count
                streamer.det_count = len(detections)
                streamer.update(annotated)

            if not args.headless:
                cv2.imshow("YOLO", annotated)
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break

            if frame_count % 30 == 0:
                ss = monitor.get()
                det_str = ", ".join(
                    f"{d['label']}" for d in detections[:3])
                if len(detections) > 3:
                    det_str += f" +{len(detections)-3}"
                print(
                    f"  #{frame_count:>5d} | {fps:.1f} FPS (avg {avg_fps:.1f})"
                    f" | {len(detections)} det"
                    f" | CPU {ss.get('cpu_usage', 0):.0f}%"
                    f" {ss.get('cpu_temp', 0):.0f}C"
                    f" | [{det_str}]"
                )

    except KeyboardInterrupt:
        pass
    finally:
        cap.release()
        monitor.stop()
        if not args.headless:
            cv2.destroyAllWindows()
        if fps_history:
            total_time = time.time() - t_start
            print(f"\n{frame_count} frames in {total_time:.1f}s"
                  f" | avg {sum(fps_history)/len(fps_history):.1f} FPS")


if __name__ == "__main__":
    main()
