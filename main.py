"""
AI 知識庫助手 v0.1.0
使用 customtkinter 建立的現代化 GUI 介面
"""

import customtkinter as ctk
import threading
import time


def ask_ai(question: str, textbox: ctk.CTkTextbox, button: ctk.CTkButton) -> None:
    """模擬 AI 回答：延遲 1 秒後顯示結果"""
    time.sleep(1)
    result = f"API 串接準備中，您輸入的問題是：{question}"
    # 使用 after() 確保在主線程更新 UI
    button.master.after(0, lambda: _update_ui(textbox, button, result, enabled=True))


def _update_ui(
    textbox: ctk.CTkTextbox,
    button: ctk.CTkButton,
    result: str,
    enabled: bool = True,
) -> None:
    """在主線程中更新 Textbox 與按鈕狀態"""
    textbox.insert("end", result + "\n\n")
    textbox.see("end")
    button.configure(text="詢問 AI", state="normal")


def on_ask_click(
    entry: ctk.CTkEntry,
    textbox: ctk.CTkTextbox,
    button: ctk.CTkButton,
) -> None:
    """點擊按鈕時啟動新線程執行 ask_ai"""
    question = entry.get().strip()
    if not question:
        textbox.insert("end", "請先輸入問題。\n\n")
        textbox.see("end")
        return

    # 按鈕變更為 Thinking... 並禁用
    button.configure(text="Thinking...", state="disabled")

    # 啟動新線程執行 ask_ai
    thread = threading.Thread(
        target=ask_ai,
        args=(question, textbox, button),
        daemon=True,
    )
    thread.start()


def main():
    # 設定主題
    ctk.set_appearance_mode("system")
    ctk.set_default_color_theme("blue")

    # 建立主視窗
    root = ctk.CTk()
    root.title("AI 知識庫助手 v0.1.0")
    root.geometry("600x500")
    root.minsize(600, 500)

    # 主框架
    main_frame = ctk.CTkFrame(root, fg_color="transparent")
    main_frame.pack(fill="both", expand=True, padx=20, pady=20)

    # 顯示標籤
    label = ctk.CTkLabel(
        main_frame,
        text="AI 知識庫助手",
        font=ctk.CTkFont(size=20, weight="bold"),
    )
    label.pack(pady=(0, 10))

    # 輸入框
    entry = ctk.CTkEntry(
        main_frame,
        placeholder_text="請輸入您的問題...",
        height=40,
        font=ctk.CTkFont(size=14),
    )
    entry.pack(fill="x", pady=(0, 10))

    # 按鈕
    button = ctk.CTkButton(
        main_frame,
        text="詢問 AI",
        command=lambda: on_ask_click(entry, textbox, button),
        height=40,
        font=ctk.CTkFont(size=14, weight="bold"),
    )
    button.pack(fill="x", pady=(0, 15))

    # 回答顯示區（大型多行文字框）
    textbox = ctk.CTkTextbox(
        main_frame,
        height=300,
        font=ctk.CTkFont(size=14),
        wrap="word",
    )
    textbox.pack(fill="both", expand=True)
    textbox.insert("end", "回答將顯示於此...\n\n")
    textbox.configure(state="normal")  # 保持可編輯以插入新內容

    root.mainloop()


if __name__ == "__main__":
    main()
