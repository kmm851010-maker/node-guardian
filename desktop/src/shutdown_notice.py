import logging
import os
import shutil
import sys
import tkinter as tk
import webbrowser
from pathlib import Path
from tkinter import ttk

from src.shutdown_notice_text import NOTICE_EN, NOTICE_KO, TITLE_EN, TITLE_KO


def _image_path() -> Path:
    # 빌드(exe)에서는 PyInstaller 임시 폴더, 개발 중에는 desktop/assets
    base = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent.parent))
    return base / "assets" / "shutdown_guide.png"


def save_notice_file() -> None:
    try:
        home = Path.home()
        desktops = [home / "Desktop"]
        for name in ("OneDrive", "OneDriveConsumer", "OneDriveCommercial"):
            if folder := os.environ.get(name):
                desktops.append(Path(folder) / "Desktop")
        desktops.extend(folder / "Desktop" for folder in home.glob("OneDrive*"))
    except (OSError, RuntimeError):
        logging.warning("바탕화면 경로 확인 실패", exc_info=True)
        return

    content = f"{NOTICE_KO.rstrip()}\n\n{'-' * 48}\n\n{TITLE_EN}\n\n{NOTICE_EN.rstrip()}\n"
    for desktop in dict.fromkeys(desktops):
        try:
            (desktop / "링크파이_종료안내.txt").write_text(content, encoding="utf-8-sig")
            try:
                shutil.copyfile(_image_path(), desktop / "링크파이_설치위치_안내.png")
            except OSError:
                logging.warning("안내 이미지 저장 실패", exc_info=True)
            return
        except OSError:
            continue
    logging.warning("바탕화면에 서비스 종료 안내 파일을 저장하지 못했습니다.")


def show_shutdown_notice() -> None:
    root = tk.Tk()
    root.title(TITLE_KO)
    root.geometry("680x640")
    root.minsize(440, 320)
    root.configure(bg="#1e1e2e")
    root.lift()
    root.attributes("-topmost", True)
    root.protocol("WM_DELETE_WINDOW", lambda: None)

    style = ttk.Style(root)
    style.theme_use("clam")
    style.configure("Title.TLabel", background="#1e1e2e", foreground="#f38ba8",
                    font=("맑은 고딕", 13, "bold"))
    ttk.Label(root, text=TITLE_KO, style="Title.TLabel").pack(pady=(24, 12))

    frame = tk.Frame(root, bg="#2a2a3e")
    frame.pack(padx=30, fill="both", expand=True)
    text = tk.Text(frame, bg="#2a2a3e", fg="#cdd6f4", font=("맑은 고딕", 10),
                   relief="flat", wrap="word", padx=16, pady=14)
    scrollbar = ttk.Scrollbar(frame, orient="vertical", command=text.yview)
    text.configure(yscrollcommand=scrollbar.set)
    scrollbar.pack(side="right", fill="y")
    text.pack(side="left", fill="both", expand=True)
    text.insert("1.0", NOTICE_KO)
    try:
        # 설치 위치 안내 이미지 (1080px → 540px)
        guide_img = tk.PhotoImage(file=str(_image_path())).subsample(2, 2)
        text.insert("end", "\n\n")
        text.image_create("end", image=guide_img)
        text.image = guide_img  # 참조 유지
    except Exception:
        logging.warning("안내 이미지 로드 실패", exc_info=True)
    text.configure(state="disabled")

    buttons = tk.Frame(root, bg="#1e1e2e")
    buttons.pack(padx=30, pady=16, fill="x")
    youtube_url = next(line.strip() for line in NOTICE_KO.splitlines()
                       if line.strip().startswith("https://youtu.be/"))
    tk.Button(buttons, text="유튜브 영상 보기", bg="#cba6f7", fg="#1e1e2e",
              font=("맑은 고딕", 11, "bold"), relief="flat", cursor="hand2",
              command=lambda: webbrowser.open(youtube_url)).pack(side="left", ipadx=16, ipady=6)
    tk.Button(buttons, text="확인", bg="#313244", fg="#a6adc8",
              font=("맑은 고딕", 10), relief="flat", cursor="hand2",
              command=root.destroy).pack(side="right", ipadx=12, ipady=6)
    root.mainloop()
