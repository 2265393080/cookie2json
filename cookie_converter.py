import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import json
import sys
import ctypes

class CookieConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Cookie转JSON工具")
        # 窗口尺寸按屏幕的 80% 设置并居中；最小尺寸为屏幕 50%
        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()
        win_w = int(screen_w * 0.6)
        win_h = int(screen_h * 0.7)
        pos_x = (screen_w - win_w) // 2
        pos_y = (screen_h - win_h) // 2
        self.root.geometry(f"{win_w}x{win_h}+{pos_x}+{pos_y}")
        try:
            self.root.minsize(int(screen_w * 0.5), int(screen_h * 0.5))
        except Exception:
            pass
        self.root.configure(bg='#f0f0f0')
        
        # 设置样式
        style = ttk.Style()
        style.theme_use('clam')
        
        self.setup_ui()
        
    def setup_ui(self):
        # 主标题
        title_label = tk.Label(
            self.root, 
            text="Cookie字符串转指纹浏览器 JSON 格式", 
            font=('Arial', 16, 'bold'),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        title_label.pack(pady=10)
        
        # 主容器
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # 左侧输入区域
        left_frame = tk.Frame(main_frame, bg='#f0f0f0')
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Cookie输入标签
        cookie_label = tk.Label(
            left_frame, 
            text="Cookie 字符串:", 
            font=('Arial', 12, 'bold'),
            bg='#f0f0f0',
            fg='#34495e'
        )
        cookie_label.pack(anchor='w', pady=(0, 5))
        
        # 过滤提示标签
        filter_label = tk.Label(
            left_frame, 
            text="注意：H_WISE_SIDS、cuid、fuid 将被自动过滤", 
            font=('Arial', 9),
            bg='#f0f0f0',
            fg='#7f8c8d'
        )
        filter_label.pack(anchor='w', pady=(0, 5))
        
        # Cookie输入框
        self.cookie_text = scrolledtext.ScrolledText(
            left_frame,
            height=15,
            wrap=tk.WORD,
            font=('Consolas', 10),
            bg='white',
            fg='#2c3e50',
            insertbackground='#3498db',
            selectbackground='#3498db',
            selectforeground='white'
        )
        self.cookie_text.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # 域名输入区域
        domain_frame = tk.Frame(left_frame, bg='#f0f0f0')
        domain_frame.pack(fill=tk.X, pady=(0, 10))
        
        domain_label = tk.Label(
            domain_frame, 
            text="域名:", 
            font=('Arial', 12, 'bold'),
            bg='#f0f0f0',
            fg='#34495e'
        )
        domain_label.pack(side=tk.LEFT)
        
        self.domain_var = tk.StringVar(value="")
        self.domain_entry = tk.Entry(
            domain_frame,
            textvariable=self.domain_var,
            font=('Arial', 11),
            bg='white',
            fg='#2c3e50',
            insertbackground='#3498db',
            width=30
        )
        self.domain_entry.pack(side=tk.LEFT, padx=(10, 0), fill=tk.X, expand=True)
        
        # 常用域名快捷按钮
        domain_btns_frame = tk.Frame(left_frame, bg='#f0f0f0')
        domain_btns_frame.pack(fill=tk.X, pady=(0, 10))
        for suffix in [".baidu.com", ".zhihu.com", ".sohu.com", ".163.com"]:
            normal_bg = '#ffffff'
            normal_fg = '#1f2937'
            hover_bg = '#e5f1ff'
            hover_fg = '#111827'
            btn = tk.Button(
                domain_btns_frame,
                text=suffix,
                command=lambda s=suffix: self.append_domain(s),
                font=('Arial', 11, 'bold'),
                bg=normal_bg,
                fg=normal_fg,
                activebackground='#dbeafe',
                activeforeground=hover_fg,
                cursor='hand2',
                relief=tk.RAISED,
                bd=1,
                highlightthickness=1,
                highlightbackground='#cbd5e1',
                padx=14,
                pady=8
            )
            btn.pack(side=tk.LEFT, padx=(0, 10))
            self._add_hover(btn, normal_bg, hover_bg, normal_fg, hover_fg)
        
        # 转换按钮
        convert_btn = tk.Button(
            left_frame,
            text="🔄 转换为JSON",
            command=self.convert_cookies,
            font=('Arial', 12, 'bold'),
            bg='#3498db',
            fg='white',
            activebackground='#2980b9',
            activeforeground='white',
            cursor='hand2',
            relief=tk.FLAT,
            padx=20,
            pady=10
        )
        convert_btn.pack(fill=tk.X, pady=10)
        
        # 右侧结果区域
        right_frame = tk.Frame(main_frame, bg='#f0f0f0')
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))
        
        # 结果标签
        result_label = tk.Label(
            right_frame, 
            text="转换结果 (JSON格式):", 
            font=('Arial', 12, 'bold'),
            bg='#f0f0f0',
            fg='#34495e'
        )
        result_label.pack(anchor='w', pady=(0, 5))
        
        # 结果显示框
        self.result_text = scrolledtext.ScrolledText(
            right_frame,
            height=20,
            wrap=tk.WORD,
            font=('Consolas', 10),
            bg='#2c3e50',
            fg='#ecf0f1',
            insertbackground='#3498db',
            selectbackground='#3498db',
            selectforeground='white',
            state=tk.DISABLED
        )
        self.result_text.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # 复制按钮
        copy_btn = tk.Button(
            right_frame,
            text="📋 复制结果",
            command=self.copy_result,
            font=('Arial', 12, 'bold'),
            bg='#27ae60',
            fg='white',
            activebackground='#229954',
            activeforeground='white',
            cursor='hand2',
            relief=tk.FLAT,
            padx=20,
            pady=10
        )
        copy_btn.pack(fill=tk.X, pady=10)
        
        # 设置默认Cookie数据
        default_cookie = ""
        self.cookie_text.insert('1.0', default_cookie)
    
    def cks2json_forBrowser(self, lpcks, domain):
        """转换Cookie字符串为完整的浏览器JSON格式"""
        import time
        json_data = []
        
        # 处理不同的分隔符格式：先统一为 "; " 格式
        # 将单独的分号替换为分号+空格，但要避免重复替换已经有空格的
        lpcks = lpcks.replace('; ', '<!SEPARATOR!>')  # 临时标记已有的正确分隔符
        lpcks = lpcks.replace(';', '; ')  # 将所有分号替换为分号+空格
        lpcks = lpcks.replace('<!SEPARATOR!>', '; ')  # 恢复原本正确的分隔符
        
        # 按统一格式分割
        arr = lpcks.split('; ')
        
        # 计算默认过期时间（当前时间 + 1年）
        default_expiration = int(time.time()) + (365 * 24 * 60 * 60)
        
        for i in range(len(arr)):
            cookie_part = arr[i].strip()  # 去除可能的前后空格
            if not cookie_part:  # 跳过空字符串
                continue
                
            arr2 = cookie_part.split('=', 1)
            
            if len(arr2) >= 1:
                cookie_name = arr2[0].strip()
                cookie_value = arr2[1].rstrip(';').strip() if len(arr2) == 2 else ''
                
                # 过滤掉不需要的Cookie项
                excluded_cookies = ['H_WISE_SIDS', 'cuid', 'fuid']
                if cookie_name in excluded_cookies:
                    continue
                
                # 构建完整的Cookie对象
                cookie_entry = {
                    "domain": domain,
                    "expirationDate": default_expiration,
                    "hostOnly": domain.startswith('.') == False,  # 如果域名不以.开头，则为hostOnly
                    "httpOnly": cookie_name.upper() in ['BDUSS', 'BDUSS_BFESS', 'STOKEN', 'STOKEN_BFESS', 'AB_SR', 'DEVSTOKEN', 'BJHSTOKEN'],  # 常见的httpOnly Cookie
                    "name": cookie_name,
                    "path": "/",
                    "sameSite": "no_restriction" if cookie_name.upper() in ['BDUSS_BFESS', 'BAIDUID_BFESS', 'AB_SR'] else None,  # 部分Cookie使用no_restriction
                    "secure": cookie_name.upper() in ['BDUSS_BFESS', 'BAIDUID_BFESS', 'AB_SR', 'PPFUID'] or domain.startswith('https'),  # 常见的secure Cookie
                    "session": False,  # 大部分Cookie都不是session Cookie
                    "storeId": None,
                    "value": cookie_value
                }
                
                # 特定Cookie的特殊处理
                if cookie_name.upper() in ['HM_LPVT_F7B8C775C6C8B6A716A75DF506FB72DF', 'RECENT_LOGIN']:
                    cookie_entry["session"] = True
                    cookie_entry.pop("expirationDate")  # session Cookie没有过期时间
                
                # RT Cookie 使用 lax sameSite
                if cookie_name.upper() == 'RT':
                    cookie_entry["sameSite"] = "lax"
                
                json_data.append(cookie_entry)
        
        value = json.dumps(json_data, ensure_ascii=False, indent=4)
        return value
    
    def convert_cookies(self):
        """执行Cookie转换"""
        try:
            # 获取输入数据
            cookie_string = self.cookie_text.get('1.0', tk.END).strip()
            domain = self.domain_var.get().strip()
            
            if not cookie_string:
                messagebox.showwarning("警告", "请输入Cookie字符串！")
                return
            
            if not domain:
                messagebox.showwarning("警告", "请输入域名！")
                return
            
            # 执行转换
            result = self.cks2json_forBrowser(cookie_string, domain)
            
            # 显示结果
            self.result_text.config(state=tk.NORMAL)
            self.result_text.delete('1.0', tk.END)
            self.result_text.insert('1.0', result)
            self.result_text.config(state=tk.DISABLED)
            
            # 显示成功消息
            # messagebox.showinfo("成功", "Cookie转换完成！")
            
        except Exception as e:
            messagebox.showerror("错误", f"转换过程中发生错误：\n{str(e)}")
    
    def copy_result(self):
        """复制结果到剪贴板"""
        try:
            result = self.result_text.get('1.0', tk.END).strip()
            if result:
                self.root.clipboard_clear()
                self.root.clipboard_append(result)
                # messagebox.showinfo("成功", "结果已复制到剪贴板！")
            else:
                messagebox.showwarning("警告", "没有可复制的内容！")
        except Exception as e:
            messagebox.showerror("错误", f"复制过程中发生错误：\n{str(e)}")

    def append_domain(self, suffix):
        """将指定域名后缀追加到域名输入框"""
        try:
            # 清空后设置为当前后缀
            self.domain_entry.delete(0, tk.END)
            self.domain_entry.insert(0, suffix)
            self.domain_var.set(suffix)
            self.domain_entry.focus_set()
        except Exception:
            # 回退到仅使用变量设置
            self.domain_var.set(suffix)

    def _add_hover(self, widget, normal_bg, hover_bg, normal_fg, hover_fg):
        """为按钮添加悬停高亮效果"""
        def on_enter(_):
            widget.config(bg=hover_bg, fg=hover_fg, relief=tk.RAISED)
        def on_leave(_):
            widget.config(bg=normal_bg, fg=normal_fg, relief=tk.RAISED)
        widget.bind("<Enter>", on_enter)
        widget.bind("<Leave>", on_leave)

def _enable_high_dpi_awareness():
    """在 Windows 上启用高 DPI 感知，减少缩放导致的模糊。"""
    try:
        if sys.platform == 'win32':
            # Windows 10+ 优先使用每显示器 V2 DPI 感知
            try:
                awareness_context = ctypes.c_void_p(-4)  # DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2
                ctypes.windll.user32.SetProcessDpiAwarenessContext(awareness_context)
                return
            except Exception:
                pass
            # 退化到 Windows 8.1 API
            try:
                ctypes.windll.shcore.SetProcessDpiAwareness(2)  # PROCESS_PER_MONITOR_DPI_AWARE
                return
            except Exception:
                pass
            # 再退化到系统 DPI 感知
            try:
                ctypes.windll.user32.SetProcessDPIAware()
            except Exception:
                pass
    except Exception:
        pass

def _apply_tk_scaling(root):
    """根据系统 DPI 设置 Tk 缩放，确保文本清晰。"""
    try:
        dpi = 96
        if sys.platform == 'win32':
            try:
                dpi = ctypes.windll.user32.GetDpiForWindow(root.winfo_id())
            except Exception:
                try:
                    dpi = ctypes.windll.user32.GetDpiForSystem()
                except Exception:
                    dpi = 96
        scaling = float(dpi) / 72.0
        root.tk.call('tk', 'scaling', scaling)
    except Exception:
        try:
            root.tk.call('tk', 'scaling', 1.0)
        except Exception:
            pass

def main():
    _enable_high_dpi_awareness()
    root = tk.Tk()
    _apply_tk_scaling(root)
    app = CookieConverter(root)
    root.mainloop()

if __name__ == "__main__":
    main() 