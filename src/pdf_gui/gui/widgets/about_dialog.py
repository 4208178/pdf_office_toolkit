"""关于对话框：版本 / 版权 / 联系方式 / 开源声明，居中于主窗口。"""

import os
import webbrowser
from pathlib import Path

import customtkinter as ctk

from ..i18n import t
from ..meta import load_meta
from ..theme import THEME_PATH, color
from .dialog_util import center_over

_PAD = 24


class AboutDialog(ctk.CTkToplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title(t("about"))
        self.resizable(False, False)
        self.transient(master)
        self.protocol("WM_DELETE_WINDOW", self._close)
        self.bind("<Escape>", lambda _e: self._close())

        meta = load_meta()
        wrap = 400
        body = ctk.CTkFrame(self, fg_color="transparent")
        body.pack(fill="both", expand=True, padx=_PAD, pady=(_PAD, 8))

        ctk.CTkLabel(body, text=t("app_title"),
                     font=ctk.CTkFont(size=20, weight="bold")
                     ).pack(anchor="w")
        ctk.CTkLabel(body, text=f"{t('about_version')} {meta['version']}",
                     text_color=color("muted_text")).pack(anchor="w", pady=(2, 12))
        ctk.CTkLabel(body, text=meta["copyright"]).pack(anchor="w", pady=2)

        # 联系方式
        contact = meta.get("contact", {})
        if contact:
            ctk.CTkLabel(body, text="联系方式", font=ctk.CTkFont(weight="bold")
                         ).pack(anchor="w", pady=(12, 2))
            email = contact.get("email", "")
            wechat = contact.get("wechat", "")
            if email:
                ctk.CTkLabel(body, text=f"邮箱：{email}",
                             wraplength=wrap, justify="left").pack(anchor="w", pady=2)
            if wechat:
                ctk.CTkLabel(body, text=f"微信：{wechat}",
                             wraplength=wrap, justify="left").pack(anchor="w", pady=2)
            note = contact.get("note", "")
            if note:
                ctk.CTkLabel(body, text=note, text_color=color("muted_text"),
                             wraplength=wrap, justify="left").pack(anchor="w", pady=(4, 0))

        # 开源声明
        orig = meta.get("original_project", "")
        if orig:
            ctk.CTkLabel(body, text=f"基于开源项目：{orig}",
                         text_color=color("muted_text"),
                         wraplength=wrap, justify="left").pack(anchor="w", pady=(12, 2))
            orig_author = meta.get("original_author", "")
            if orig_author:
                ctk.CTkLabel(body, text=f"原作者：{orig_author}",
                             text_color=color("muted_text"),
                             wraplength=wrap, justify="left").pack(anchor="w", pady=2)
            orig_repo = meta.get("original_repository", "")
            if orig_repo:
                ctk.CTkLabel(body, text=f"原项目：{orig_repo}",
                             text_color=color("muted_text"),
                             wraplength=wrap, justify="left").pack(anchor="w", pady=2)
            license_name = meta.get("license", "")
            if license_name:
                ctk.CTkLabel(body, text=f"协议：{license_name}",
                             text_color=color("muted_text"),
                             wraplength=wrap, justify="left").pack(anchor="w", pady=2)

        ctk.CTkLabel(body, text=t("about_theme"), font=ctk.CTkFont(weight="bold")
                     ).pack(anchor="w", pady=(16, 2))
        ctk.CTkLabel(body, text=str(THEME_PATH), text_color=color("muted_text"),
                     wraplength=wrap, justify="left").pack(anchor="w")
        ctk.CTkButton(body, text=t("about_open_theme"), width=140,
                      command=self._open_theme
                      ).pack(anchor="w", pady=(6, 0))
        ctk.CTkLabel(body, text=t("about_restart_hint"), text_color=color("muted_text")
                     ).pack(anchor="w", pady=(2, 0))

        ctk.CTkButton(body, text=t("close_btn"), width=96,
                      command=self._close).pack(anchor="e", pady=(18, 0))

        center_over(self, master, min_width=460)
        self.lift()
        self.grab_set()
        self.focus_force()

    @staticmethod
    def _open_theme() -> None:
        path = Path(THEME_PATH)
        opener = getattr(os, "startfile", None)
        if opener is not None and path.exists():
            opener(path)

    def _close(self) -> None:
        try:
            self.grab_release()
        except Exception:
            pass
        self.destroy()
