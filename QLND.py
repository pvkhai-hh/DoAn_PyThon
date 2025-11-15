from tkinter import *
import mysql.connector
import tkinter.messagebox
from PIL import Image, ImageTk
from tkinter import ttk
import tkinter as tk
import re
from tkinter import messagebox
from DatabaseQLND import get_connection
from tkinter import messagebox
from DatabaseQLND import get_connection
from tkcalendar import DateEntry

#---------------------------------------------Form Đăng nhập---------------------------------------------------
class Login:
    def __init__(self, root):
        self.root = root 
        self.root.title("Quản lý cửa hàng mua bán thuốc nông dược ")
        root.config(bg="#C2FFB4")
        
        # Đặt kích thước cửa sổ
        self.window_width = 380 
        self.window_height = 300 

        # Tạo các biến cho đăng nhập
        self.username = StringVar()
        self.password = StringVar()

        #Căn giữa
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        x = (screen_width // 2) - (self.window_width // 2)
        y = (screen_height // 2) - (self.window_height // 2)
        root.geometry(f"{self.window_width}x{self.window_height}+{x}+{y}")

        #Logo
        self.logo_image = Image.open(r"D:\NĂM 3\HK1\Chuyên đề Python\Đồ án Python\Logo1.PNG")   # thay bằng đường dẫn ảnh của bạn
        self.logo_image = self.logo_image.resize((80, 80))
        self.logo_photo = ImageTk.PhotoImage(self.logo_image)
        self.logo_label = Label(root, image=self.logo_photo, bg='#C2FFB4')
        self.logo_label.place(x=145, y=20)

        # Tạo các nhãn và ô nhập cho đăng nhập
        Label(root, text = "Tên đăng nhập: ", font=('times new roman', 13, 'bold'), bg = "#C2FFB4").place(x = 30, y = 120)
        self.entry_username = Entry(root, textvariable=self.username, font=('Times New Roman', 14))
        self.entry_username.place(x=150, y=120)

        Label(root, text="Mật khẩu: ", font=('times new roman', 13, 'bold'), bg = "#C2FFB4").place(x = 65, y = 160)
        self.entry_password = Entry(root, textvariable=self.password, show='*', font=('Times New Roman', 14))
        self.entry_password.place(x=150, y=160)

        Button(root, text="Đăng nhập", command=self.login, font=('Times New Roman', 13), bg="#58D68D", width=10).place(x=70, y=230)
        Button(root, text="Đăng ký" #,command=self.mo_form_dang_ky
               ,font=('Times New Roman', 13), bg="#5DADE2", width=10).place(x=210, y=230)
        self.entry_username.focus_set()

    def login(self):
        user = self.username.get().strip()
        pw = self.password.get().strip()

        if user == "" or pw == "":
            messagebox.showerror("Lỗi", "Vui lòng nhập tên đăng nhập và mật khẩu")
            return
        # ADMIN → vào toàn bộ hệ thống
        if user == "admin" and pw == "123":
            messagebox.showinfo("Thành công", "Đăng nhập thành công với quyền Admin!")
            self.root.destroy()
            QuanLyThuoc(Tk(), quyen="admin")
            return
        try:
            conn = get_connection()
            cur = conn.cursor()
            sql = "SELECT manv, hoten FROM nhanvien WHERE tendangnhap=%s AND matkhau=%s"
            cur.execute(sql, (user, pw))
            nv = cur.fetchone()
            conn.close()

            if nv:
                messagebox.showinfo("Thành công", f"Xin chào {nv[1]}!")
                self.root.destroy()
                QuanLyThuoc(Tk(), quyen="nhanvien", nhanvien=nv)
            else:
                messagebox.showerror("Lỗi", "Tên đăng nhập hoặc mật khẩu không đúng")
                 # Xóa nội dung trong ô nhập
                self.entry_username.delete(0, tkinter.END)
                self.entry_password.delete(0, tkinter.END)
                # Đặt trỏ chuột lại tại ô tên đăng nhập
                self.entry_username.focus_set()

        except Exception as e:
            messagebox.showerror("Lỗi", f"Lỗi kết nối cơ sở dữ liệu:\n{e}")
    # ======= FORM ĐĂNG KÝ =======
    def mo_form_dang_ky(self):
        self.root.withdraw()  # Ẩn cửa sổ đăng nhập
        win = Toplevel(self.root)
        win.title("Đăng ký nhân viên")
        win.geometry("400x400")
        win.config(bg="#C2FFB4")

        Label(win, text="ĐĂNG KÝ NHÂN VIÊN", font=('Times New Roman', 16, 'bold'), bg="#C2FFB4").pack(pady=10)

        # Các ô nhập
        labels = ["Mã NV:", "Họ tên:", "Số điện thoại:", "Email:", "Tên đăng nhập:", "Mật khẩu:"]
        entries = {}
        for i, txt in enumerate(labels):
            Label(win, text=txt, font=('Times New Roman', 12, 'bold'), bg="#C2FFB4").place(x=30, y=60 + i*40)
            e = Entry(win, font=('Times New Roman', 12), width=25)
            e.place(x=160, y=60 + i*40)
            entries[txt] = e

        def luu_nhan_vien():
            data = [entries[lbl].get().strip() for lbl in labels]
            if any(d == "" for d in data):
                messagebox.showerror("Lỗi", "Vui lòng nhập đầy đủ thông tin!")
                return
            try:
                conn = get_connection()
                cur = conn.cursor()
                sql = """INSERT INTO nhanvien (manv, hoten, sodienthoai, email, tendangnhap, matkhau) VALUES (%s, %s, %s, %s, %s, %s)"""
                cur.execute(sql, tuple(data))
                conn.commit()
                conn.close()
                messagebox.showinfo("Thành công", "Đăng ký tài khoản thành công!")
                win.destroy()           # Đóng form đăng ký
                self.root.deiconify()   # Hiện lại form đăng nhập
            except Exception as e:
                messagebox.showerror("Lỗi", f"Không thể lưu nhân viên!\n{e}")
        Button(win, text="Đăng ký", command=luu_nhan_vien, font=('Times New Roman', 13), bg="#5DADE2", fg="white", width=10).place(x=150, y=320)
        def on_close():
            win.destroy()
            self.root.deiconify()
        win.protocol("WM_DELETE_WINDOW", on_close)

class QuanLyThuoc:
    def __init__(self, root, quyen="admin", nhanvien=None):
        self.root = root
        self.quyen = quyen
        self.nhanvien = nhanvien
        self.root.title("Quản lý cửa hàng thuốc nông dược")
        self.root.geometry("1200x700")
        self.root.config(bg="#C2FFB4")

        # ==================== STYLE CHO TAB ====================
        style = ttk.Style()
        style.theme_use("default")

        style.configure("TNotebook.Tab", font=("Times New Roman", 14, "bold"), padding=[25, 10], background="#A9DFBF", foreground="black")
        style.map("TNotebook.Tab", background=[("selected", "#7FB77E")], expand=[("selected", [1, 1, 1, 0])])

        style.configure("TNotebook", background="#7DCEA0", borderwidth=0)

        # ==================== MENU ====================
        menubar = tk.Menu(self.root)

        # --- Menu Hệ thống ---
        menu_hethong = tk.Menu(menubar, tearoff=0)
        menu_hethong.add_command(label="Trang chủ", command=lambda: None)  # Giữ nguyên giao diện chính
        # menu_hethong.add_separator()  # <-- thêm dòng gạch ngăn cách
        menu_hethong.add_command(label="Đăng xuất", command=self.dang_xuat)
        menubar.add_cascade(label="Hệ thống", menu=menu_hethong)

        # --- Menu Trợ giúp ---
        menubar.add_command(label="Trợ giúp", command=self.show_help)
        self.root.config(menu=menubar)

        # ==================== TAB CONTROL ====================
        tab_control = ttk.Notebook(self.root)
        tab_thuoc = tk.Frame(tab_control, bg="#D5F5E3")
        tab_banhang = tk.Frame(tab_control, bg="#E8F8F5")
        tab_khachhang = tk.Frame(tab_control, bg="#D5F5E3")
        tab_baocao = tk.Frame(tab_control, bg="#C2FFB4")
        # Quyền: nếu là nhân viên → chỉ có tab bán hàng
        if self.quyen == "admin":
            tab_control.add(tab_thuoc, text="Thuốc")
            tab_control.add(tab_banhang, text="Bán hàng")
            tab_control.add(tab_khachhang, text="Khách hàng")
            tab_control.add(tab_baocao, text="Báo cáo")
        else:
            tab_control.add(tab_banhang, text="Bán hàng")
        tab_control.pack(fill="both", expand=True)

        # Gọi hàm giao diện tương ứng
        if self.quyen == "admin":
            self.giao_dien_thuoc(tab_thuoc)
            self.giao_dien_ban_hang(tab_banhang)
            self.giao_dien_khach_hang(tab_khachhang)
            self.giao_dien_bao_cao(tab_baocao)
        else:
            self.giao_dien_ban_hang(tab_banhang)


    # ===================== GIAO DIỆN QUẢN LÝ THUỐC =====================
    def giao_dien_thuoc(self, frame_main):
        # Tiêu đề
        lbl_title = tk.Label(frame_main, text="QUẢN LÝ THUỐC", font=("Times New Roman", 24, "bold"), bg="#D5F5E3", fg="black")
        lbl_title.pack(pady=15)

        # ====== FRAME NHẬP THÔNG TIN ======
        frame_info = tk.LabelFrame(frame_main, text="Nhập thông tin", font=("Times New Roman", 16, "bold"), bg="#A9DFBF", fg="black", padx=20, pady=20)
        frame_info.place(relx=0.5, rely=0.28, anchor='center', width=950, height=250)

        # Tạo danh sách label
        labels_left = ["Mã sản phẩm:", "Tên Thuốc:", "Mã loại:", "Đơn vị tính:"]
        labels_right = ["Số lượng tồn:", "Đơn giá nhập:", "Đơn giá bán:", "Nhà sản xuất:"]
        self.entries = {}

        # Cột trái
        for i, text in enumerate(labels_left):
            lbl = tk.Label(frame_info, text=text, font=("Times New Roman", 13, "bold"), bg="#A9DFBF", anchor='e', width=15)
            lbl.grid(row=i, column=0, padx=5, pady=6, sticky="e")
            entry = tk.Entry(frame_info, font=("Times New Roman", 13), justify='center', width=20)
            entry.grid(row=i, column=1, padx=10, pady=6)
            self.entries[text] = entry

        # Cột phải
        for i, text in enumerate(labels_right):
            lbl = tk.Label(frame_info, text=text, font=("Times New Roman", 13, "bold"), bg="#A9DFBF", anchor='e', width=15)
            lbl.grid(row=i, column=2, padx=5, pady=6, sticky="e")
            entry = tk.Entry(frame_info, font=("Times New Roman", 13), justify='center', width=20)
            entry.grid(row=i, column=3, padx=10, pady=6)
            self.entries[text] = entry

        # ====== KHỐI NÚT CHỨC NĂNG (CĂN GIỮA THEO CHIỀU DỌC) ======
        frame_buttons = tk.Frame(frame_info, bg="#A9DFBF")
        frame_buttons.grid(row=0, column=4, rowspan=4, padx=30, pady=5, sticky="nsew")

        # ====== KHỐI NÚT CHỨC NĂNG ======
        frame_buttons = tk.Frame(frame_info, bg="#A9DFBF")
        frame_buttons.grid(row=0, column=4, rowspan=4, padx=30, pady=5, sticky="nsew")

        btn_them = tk.Button(frame_buttons, text="Thêm", width=10, font=("Times New Roman", 13, "bold"), bg="#4CAF50", fg="white", command=self.them)
        btn_them.grid(row=0, column=0, pady=8)

        btn_sua = tk.Button(frame_buttons, text="Sửa", width=10, font=("Times New Roman", 13, "bold"), bg="#FFC107", fg="black", command=self.sua)
        btn_sua.grid(row=1, column=0, pady=8)

        btn_luu = tk.Button(frame_buttons, text="Lưu", width=10, font=("Times New Roman", 13, "bold"), bg="#2196F3", fg="white", command=self.luu)
        btn_luu.grid(row=2, column=0, pady=8)

        btn_xoa = tk.Button(frame_buttons, text="Xóa", width=10, font=("Times New Roman", 13, "bold"), bg="#E53935", fg="white", command=self.xoa)
        btn_xoa.grid(row=3, column=0, pady=8)

        # ====== BẢNG DỮ LIỆU ======
        columns = ("Mã sản phẩm", "Tên Thuốc", "Mã Loại", "Đơn vị tính", "Số lượng tồn", "Đơn giá nhập", "Đơn giá bán", "Nhà sản xuất")

        frame_table = tk.Frame(frame_main, bg="#7DCEA0")
        frame_table.place(relx=0.5, rely=0.75, anchor='center', width=1200, height=300)


        # --- Style cho Treeview ---
        style = ttk.Style()
        style.configure("Treeview.Heading", font=('Times New Roman', 12, 'bold'))  # In đậm tiêu đề
        style.configure("Treeview", font=('Times New Roman', 12), rowheight=25)   # Font cho dữ liệu

        tree_scroll_y = tk.Scrollbar(frame_table, orient="vertical")
        tree_scroll_y.pack(side="right", fill="y")

        self.tree = ttk.Treeview(frame_table, columns=columns, yscrollcommand=tree_scroll_y.set, show="headings")
        tree_scroll_y.config(command=self.tree.yview)

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=130, anchor="center")

        self.tree.pack(fill="both", expand=True)

        self.load_data()
        self.tree.bind("<<TreeviewSelect>>", self.on_tree_select) # Khi click chọn 1 dòng thì tự động đổ dữ liệu lên form


    # ===================== CÁC HÀM XỬ LÝ =====================
    def show_help(self):
        help_window = tk.Toplevel(self.root)
        help_window.title("Trợ giúp")
        help_window.geometry("400x250")
        help_window.config(bg="#C2FFB4")
        help_window.resizable(False, False)

        # --- Tiêu đề ---
        tk.Label(help_window, text="THÔNG TIN LIÊN HỆ", font=("Times New Roman", 18, "bold"), bg="#C2FFB4", fg="blue").pack(pady=15)

        # --- Nội dung in đậm tiêu đề ---
        frame_info = tk.Frame(help_window, bg="#C2FFB4")
        frame_info.pack(pady=10)

        # Dòng 1: Địa chỉ
        tk.Label(frame_info, text="Địa chỉ:", font=("Times New Roman", 13, "bold"), bg="#C2FFB4").grid(row=0, column=0, sticky="e", padx=10, pady=5)
        tk.Label(frame_info, text="Long Xuyên, An Giang", font=("Times New Roman", 13), bg="#C2FFB4").grid(row=0, column=1, sticky="w")

        # Dòng 2: Số điện thoại
        tk.Label(frame_info, text="Số điện thoại:", font=("Times New Roman", 13, "bold"), bg="#C2FFB4").grid(row=1, column=0, sticky="e", padx=10, pady=5)
        tk.Label(frame_info, text="0366308220", font=("Times New Roman", 13), bg="#C2FFB4").grid(row=1, column=1, sticky="w")

        # Dòng 3: Email
        tk.Label(frame_info, text="Email:", font=("Times New Roman", 13, "bold"), bg="#C2FFB4").grid(row=2, column=0, sticky="e", padx=10, pady=5)
        tk.Label(frame_info, text="nongduoc_lx@gmail.com", font=("Times New Roman", 13), bg="#C2FFB4").grid(row=2, column=1, sticky="w")

        # Nút Đóng
        tk.Button(help_window, text="Đóng", command=help_window.destroy, font=("Times New Roman", 12, "bold"), bg="#A1BFA0", width=10).pack(pady=15)

    def dang_xuat(self):
        from tkinter import messagebox, Tk

        xac_nhan = messagebox.askyesno("Xác nhận", "Bạn có chắc chắn muốn đăng xuất không?")
        if xac_nhan:
            self.root.destroy()  # đóng form hiện tại

            # Mở lại form đăng nhập
            root_login = Tk()
            app = Login(root_login)
            root_login.mainloop()


    def them(self):
        data = (
        self.entries["Mã sản phẩm:"].get(),
        self.entries["Tên Thuốc:"].get(),
        self.entries["Mã loại:"].get(),
        self.entries["Đơn vị tính:"].get(),
        self.entries["Số lượng tồn:"].get(),
        self.entries["Đơn giá nhập:"].get(),
        self.entries["Đơn giá bán:"].get(),
        self.entries["Nhà sản xuất:"].get()
    )

        # Kiểm tra rỗng
        if any(v.strip() == "" for v in data):
            messagebox.showwarning("Thiếu dữ liệu", "Phải nhập đầy đủ dữ liệu.")
            return
        
        # Kiểm tra trùng mã sản phẩm hoặc tên thuốc trong bảng
        for child in self.tree.get_children():
            values = self.tree.item(child, "values")
            if data[0] == values[0] or data[1].lower() == values[1].lower():
                messagebox.showwarning("Trùng dữ liệu", "Mã sản phẩm hoặc Tên thuốc đã tồn tại.")
                return

        # Thêm vào bảng
        self.tree.insert("", "end", values=data)

        # Xóa trắng sau khi thêm
        for key in self.entries:
            self.entries[key].delete(0, tk.END)


    def xoa(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Chưa chọn", "Phải chọn 1 dòng để xóa.")
            return
        for item in selected:
            self.tree.delete(item)
    
    def sua(self):
        self.is_editing = False
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Chưa chọn", "Phải chọn 1 dòng để sửa.")
            return

        item = selected[0]

        # Lấy dữ liệu từ Entry
        new_values = (
        self.entries["Mã sản phẩm:"].get(),
        self.entries["Tên Thuốc:"].get(),
        self.entries["Mã loại:"].get(),
        self.entries["Đơn vị tính:"].get(),
        self.entries["Số lượng tồn:"].get(),
        self.entries["Đơn giá nhập:"].get(),
        self.entries["Đơn giá bán:"].get(),
        self.entries["Nhà sản xuất:"].get()
    )

        # Kiểm tra rỗng
        if any(v.strip() == "" for v in new_values):
            messagebox.showwarning("Thiếu dữ liệu", "Phải nhập đầy đủ dữ liệu.")
            return

        # Cập nhật lại dòng
        self.tree.item(item, values=new_values)
        messagebox.showinfo("Thành công", "Đã cập nhật dữ liệu.")

    def luu(self):
        conn = get_connection()
        if conn is None:
            messagebox.showerror("Lỗi", "Không thể kết nối MySQL")
            return

        cursor = conn.cursor()

        try:
            # 1. Lấy danh sách mathuoc đang có trong TreeView
            tree_data = []
            for child in self.tree.get_children():
                values = self.tree.item(child, "values")
                tree_data.append(values)

            # 2. Lấy danh sách mathuoc hiện có trong database
            cursor.execute("SELECT mathuoc FROM thuoc")
            db_data = [row[0] for row in cursor.fetchall()]

            # 3. Lấy danh sách mathuoc đang được sử dụng trong bảng chitiethd
            cursor.execute("SELECT DISTINCT mathuoc FROM chitiethd")
            used_data = [row[0] for row in cursor.fetchall()]

            # -------------------------
            # A) CẬP NHẬT + THÊM MỚI
            # -------------------------
            for item in tree_data:
                mathuoc = item[0]

                if mathuoc in db_data:
                    # UPDATE nếu đã tồn tại
                    cursor.execute("""
                    UPDATE thuoc SET tenthuoc=%s, maloai=%s, donvitinh=%s,
                        soluongton=%s, dongianhap=%s, dongiaban=%s, nhasanxuat=%s
                    WHERE mathuoc=%s
                """, (item[1], item[2], item[3], item[4], item[5], item[6], item[7], mathuoc))
                else:
                    # INSERT nếu chưa có
                    cursor.execute("""
                    INSERT INTO thuoc (mathuoc, tenthuoc, maloai, donvitinh, 
                        soluongton, dongianhap, dongiaban, nhasanxuat)
                    VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
                """, item)

            # -------------------------
            # B) XÓA NHỮNG mathuoc KO CÒN TRONG TREEVIEW
            # -------------------------
            for mathuoc in db_data:
                if mathuoc not in [item[0] for item in tree_data]:

                    if mathuoc in used_data:
                        # Không cho xóa vì có khóa ngoại
                        messagebox.showwarning("Không thể xóa",
                            f"Mã thuốc {mathuoc} đang được sử dụng trong hóa đơn nên không được phép xóa.")
                        continue

                    # DELETE an toàn
                    cursor.execute("DELETE FROM thuoc WHERE mathuoc=%s", (mathuoc,))

            conn.commit()
            messagebox.showinfo("Thành công", "Dữ liệu đã được cập nhật vào MySQL.")

        except Exception as e:
            conn.rollback()  # hoàn tác khi lỗi
            messagebox.showerror("Lỗi", f"Lỗi khi lưu dữ liệu:\n{e}")

        finally:
            conn.close()

    
    def on_tree_select(self, event):
        selected = self.tree.selection()
        if not selected:
            return  # Không chọn gì thì thoát

        item = selected[0]
        values = self.tree.item(item, "values")

        # Lấy danh sách các ô nhập trong form theo đúng thứ tự cột
        entry_keys = [
            "Mã sản phẩm:", "Tên Thuốc:", "Mã loại:", "Đơn vị tính:",
            "Số lượng tồn:", "Đơn giá nhập:", "Đơn giá bán:", "Nhà sản xuất:"
       ]

        # Gán từng giá trị vào từng ô nhập
        for key, val in zip(entry_keys, values):
            self.entries[key].delete(0, tk.END)
            self.entries[key].insert(0, val)
    
    def load_data(self):
        conn = get_connection()
        if conn is None:
            messagebox.showerror("Lỗi", "Không thể kết nối MySQL")
            return
    
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM thuoc")
        rows = cursor.fetchall()

        for row in rows:
            self.tree.insert("", "end", values=row)

        conn.close()
    
#==================== GIAO DIỆN BÁN HÀNG ====================
    def giao_dien_ban_hang(self, frame):
        # ========== TIÊU ĐỀ ==========
        lbl_title = tk.Label(frame, text="QUẢN LÝ BÁN HÀNG", font=("Times New Roman", 28, "bold"), bg="#E8F8F5")
        lbl_title.pack(pady=15)

        # ========== FRAME CHÍNH ==========
        frame_main = tk.Frame(frame, bg="#D6EDE8")
        frame_main.pack(fill="both", expand=True, padx=20, pady=10)

        frame_main.columnconfigure(0, weight=1)
        frame_main.columnconfigure(1, weight=1)

        # ========== FRAME TRÁI (DANH SÁCH SẢN PHẨM) ==========
        frame_left = tk.Frame(frame_main, bg="#D6EDE8")
        frame_left.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

        lbl_search = tk.Label(frame_left, text="🔍 Tìm kiếm sản phẩm", font=("Times New Roman", 14), bg="#D6EDE8")
        lbl_search.pack(anchor="w", pady=5)

        # ---- Khung chứa Entry + nút Tìm ----
        search_box = tk.Frame(frame_left, bg="#D6EDE8")
        search_box.pack(anchor="w", pady=5)

        self.entry_search = tk.Entry(search_box, width=25, font=("Times New Roman", 13))
        self.entry_search.pack(side="left", ipady=3)

        btn_search = tk.Button(search_box, text="Tìm", font=("Times New Roman", 12, "bold"), bg="#5DADE2", fg="white", width=6, command=self.tim_kiem_san_pham)
        btn_search.pack(side="left", padx=8)

        columns = ("stt", "ma", "ten", "loai", "dvt", "ton", "gia")
        self.tree_sp = ttk.Treeview(
        frame_left, columns=columns, show="headings", height=18)

        for col, name in zip(columns,["STT", "Mã SP", "Tên Thuốc", "Loại", "Đơn vị tính", "Tồn kho", "Đơn giá"]):
            self.tree_sp.heading(col, text=name)
            self.tree_sp.column(col, width=110, anchor="center")

        self.tree_sp.pack(fill="both", expand=True)
        self.tree_sp.bind("<Double-1>", self.chon_san_pham)


        # ========== LINE NGĂN ==========
        tk.Frame(frame_main, width=2, bg="black").grid(row=0, column=0, sticky="e")

        # ========== FRAME PHẢI ==========
        frame_right = tk.Frame(frame_main, bg="#D6EDE8")
        frame_right.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)

        # ---------- THÔNG TIN ----------
        info_frame = tk.Frame(frame_right, bg="#D6EDE8")
        info_frame.pack(anchor="w")
        
        # --- Nhân viên ---
        tk.Label(info_frame, text="Nhân viên", font=("Times New Roman", 14), bg="#D6EDE8").grid(row=0, column=0, padx=5, pady=8)
        self.cb_nv = ttk.Combobox(info_frame, width=20, font=("Times New Roman", 12))
        self.cb_nv.grid(row=0, column=1)
        self.load_nhan_vien() #GỌI LOAD DỮ LIỆU TỪ MYSQL
        
        # --- Khách hàng ---
        tk.Label(info_frame, text="Khách hàng", font=("Times New Roman", 14), bg="#D6EDE8").grid(row=1, column=2, padx=5, pady=8)
        self.cb_kh = ttk.Combobox(info_frame, width=20, font=("Times New Roman", 12))
        self.cb_kh.grid(row=1, column=3)
        self.load_khach_hang() #GỌI LOAD DỮ LIỆU TỪ MYSQL
        

        # --- Ngày---
        tk.Label(info_frame, text="Ngày", font=("Times New Roman", 14), bg="#D6EDE8").grid(row=0, column=2, padx=10)
        self.date = DateEntry(info_frame, width=15, date_pattern="dd/mm/yyyy", font=("Times New Roman", 12))
        self.date.grid(row=0, column=3)
        
        # --- Mã HĐ ---
        tk.Label(info_frame, text="Mã HĐ", font=("Times New Roman", 14), bg="#D6EDE8").grid(row=1, column=0, padx=5, pady=8)
        self.entry_mahd = tk.Entry(info_frame, width=22, font=("Times New Roman", 12))
        self.entry_mahd.grid(row=1, column=1)
        self.entry_mahd.insert(0, "HD0")

        # ----------- BẢNG SẢN PHẨM CHỌN -----------
        tk.Label(frame_right, text="Sản phẩm đã chọn", font=("Times New Roman", 18, "bold"), bg="#D6EDE8").pack(pady=10)
        frame_chon = tk.Frame(frame_right, bg="#D6EDE8")
        frame_chon.pack(fill="x")

        columns2 = ("ten", "sl", "gia", "thanhtien")
        self.tree_chon = ttk.Treeview(frame_chon, columns=columns2, show="headings", height=7)
        # ================== LABLE TỔNG TIỀN ==================
        total_frame = tk.Frame(frame_right, bg="#D6EDE8")
        total_frame.pack(fill="x", pady=10)

        tk.Label(total_frame, text="Tổng tiền:", bg="#D6EDE8", font=("Times New Roman", 16, "bold")).pack(side="left", padx=5)

        self.lbl_tong_tien = tk.Label(total_frame, text="0 đ", bg="#D6EDE8",font=("Times New Roman", 16, "bold"), fg="red")
        self.lbl_tong_tien.pack(side="right", padx=5)

        for col, name in zip(columns2, ["Tên sản phẩm", "SL", "Đơn giá", "Thành tiền"]):
            self.tree_chon.heading(col, text=name)
            self.tree_chon.column(col, width=130, anchor="center")

        self.tree_chon.pack(fill="both")
        self.tree_sp.bind("<<TreeviewSelect>>", self.chon_san_pham)


        self.frame_soluong = tk.Frame(frame_right, bg="#D6EDE8")
        self.frame_soluong.pack(pady=10, fill="x")


        # ---------- NÚT ----------
        frame_btn = tk.Frame(frame_right, bg="#D6EDE8")
        frame_btn.pack(pady=25)

        tk.Button(frame_btn, text="Hủy", width=12, bg="#ff4d4d", fg="white", font=("Times New Roman", 14), command=self.huy_gio_hang).pack(side="left", padx=15)

        tk.Button(frame_btn, text="Thanh Toán", width=15, bg="#9acd32", fg="black", font=("Times New Roman", 14), command=self.mo_hoa_don).pack(side="left", padx=15)
        self.load_san_pham()

    
    def load_san_pham(self):
        try:
            conn = get_connection()
            cursor = conn.cursor()

            query = """SELECT  t.mathuoc, t.tenthuoc, l.tenloai, t.donvitinh, t.soluongton, t.dongiaban FROM thuoc t INNER JOIN loaithuoc l ON t.maloai = l.maloai ORDER BY t.mathuoc"""

            cursor.execute(query)
            rows = cursor.fetchall()

           # Xóa dữ liệu cũ
            for item in self.tree_sp.get_children():
                self.tree_sp.delete(item)

            # Đổ dữ liệu
            stt = 1
            for r in rows:
                self.tree_sp.insert("", "end", values=(stt,r[0], r[1], r[2], r[3], r[4], f"{int(r[5]):,} đ"))
                stt += 1

            conn.close()

        except Exception as e:
            messagebox.showerror("Lỗi load sản phẩm", str(e))
    
    def load_khach_hang(self):
        try:
            conn = get_connection()   
            cur = conn.cursor()
        
            cur.execute("SELECT makh, hoten FROM khachhang ORDER BY hoten")
            rows = cur.fetchall()

            print(">>> DEBUG KH - Database:", conn.database)
            print(">>> DEBUG KH - Rows:", rows)

            ds = [f"{r[0]} - {r[1]}" for r in rows]   # Ví dụ: KH001 - Nguyễn Văn A
            print(">>> DEBUG KH - Combobox Values:", ds)
            self.cb_kh["values"] = ds

            if ds:
                self.cb_kh.set(ds[0])  # chọn dòng đầu tiên

            conn.close()

        except Exception as e:
            print("Lỗi load khách hàng:", e)
        

    def tim_kiem_san_pham(self):
        keyword = self.entry_search.get().strip()

        try:
            conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="12345679",
            database="QuanLyNongDuoc"
        )
            cursor = conn.cursor()

            sql = """SELECT t.mathuoc, t.tenthuoc, l.tenloai, t.donvitinh, t.soluongton, t.dongiaban FROM THUOC t JOIN LOAITHUOC l ON t.maloai = l.maloai WHERE t.tenthuoc LIKE %s OR t.mathuoc LIKE %s"""
            cursor.execute(sql, (f"%{keyword}%", f"%{keyword}%"))
            results = cursor.fetchall()
            conn.close()

            # Xóa bảng cũ
            for item in self.tree_sp.get_children():
                self.tree_sp.delete(item)

            # Đổ dữ liệu vào Treeview
            stt = 1
            for row in results:
                self.tree_sp.insert("", "end", values=(stt, row[0], row[1], row[2], row[3], row[4], f"{row[5]:,} đ"))
                stt += 1

        except mysql.connector.Error as err:
            messagebox.showerror("Lỗi MySQL", f"{err}")
    
    def load_nhan_vien(self):
        try:
            conn = get_connection()
            cur = conn.cursor()

            sql = "SELECT manv, hoten FROM nhanvien ORDER BY hoten"
            cur.execute(sql)
            rows = cur.fetchall()

            # Tạo danh sách nhân viên dưới dạng "manv - hoten"
            danh_sach = [f"{r[0]} - {r[1]}" for r in rows]

            # Cập nhật Combobox
            self.cb_nv["values"] = danh_sach

            # Chọn nhân viên đầu tiên làm mặc định
            if danh_sach:
                self.cb_nv.set(danh_sach[0])

            conn.close()

        except Exception as e:
            print("Lỗi load nhân viên:", e)


    def chon_san_pham(self, event=None):
        selected = self.tree_sp.focus()
        if not selected:
            return

        values = self.tree_sp.item(selected, "values")
        # values = (STT, mã, tên, loại, dvt, tồn, giá)

        ten = values[2]
        gia_str = values[6].replace(" đ", "").replace(",", "")
        gia = int(gia_str)

       # Kiểm tra nếu sản phẩm đã có → tăng SL
        for item in self.tree_chon.get_children():
            row = self.tree_chon.item(item, "values")
            if row[0] == ten:
                sl = int(row[1]) + 1
                thanhtien = sl * gia
                self.tree_chon.item(item, values=(ten, sl, f"{gia:,} đ", f"{thanhtien:,} đ"))
                self.cap_nhat_tong_tien() #Gọi hàm cập nhật tổng tiền
                return

        # Nếu chưa có → thêm mới
        self.tree_chon.insert("", "end",
            values=(ten, 1, f"{gia:,} đ", f"{gia:,} đ"))
        
        self.cap_nhat_tong_tien() #Gọi hàm cập nhật tổng tiền
        
    def cap_nhat_tong_tien(self):
        tong = 0
        for item in self.tree_chon.get_children():
            values = self.tree_chon.item(item, "values")
            thanhtien = values[3].replace(" đ", "").replace(",", "")
            tong += int(thanhtien)

        self.lbl_tong_tien.config(text=f"{tong:,} đ")

    def huy_gio_hang(self):
        # Xóa tất cả các mục trong bảng sản phẩm đã chọn (tree_chon)
        for item in self.tree_chon.get_children():
            self.tree_chon.delete(item)
    
        # Cập nhật lại tổng tiền sau khi xóa
        self.cap_nhat_tong_tien()

    def mo_hoa_don(self):
        # Lấy thông tin nhân viên
        ten_nv = self.cb_nv.get()  

        # Lấy mã hóa đơn
        ma_hd = self.entry_mahd.get()      

        # ---- LẤY KHÁCH HÀNG ----
        makh = self.lay_ma_khach_hang()
        chuoi_kh = self.cb_kh.get()
        ten_kh = chuoi_kh.split(" - ", 1)[1] if " - " in chuoi_kh else chuoi_kh

        # Lấy ngày hiện tại
        import datetime
        ngay = datetime.datetime.now().strftime("%d/%m/%Y")

        # Lấy danh sách sản phẩm
        danh_sach = []
        tong_tien = 0

        for item in self.tree_chon.get_children():
            ten, sl, gia, thanhtien = self.tree_chon.item(item, "values")

            gia_num = int(gia.replace(" đ", "").replace(",", ""))
            tt_num = int(thanhtien.replace(" đ", "").replace(",", ""))

            tong_tien += tt_num
            danh_sach.append((ten, sl, gia, thanhtien))
        
        self.tongtien_hd = tong_tien

        # Sau khi lấy đủ dữ liệu, mở cửa sổ hóa đơn
        self.hien_hoa_don(ma_hd, ten_nv, ten_kh, makh, ngay, danh_sach, tong_tien)

    def hien_hoa_don(self, ma_hd, ten_nv, ten_kh, makh, ngay, danh_sach, tong_tien):

        win = tk.Toplevel(self.root)
        win.title("Hóa Đơn Bán Hàng")
        win.geometry("500x620")
        win.config(bg="white")

        # ======= HEADER =======
        frame_top = tk.Frame(win, bg="white")
        frame_top.pack(fill="x", pady=10, padx=15)

        # --- Hàng 1: Mã hóa đơn ---
        tk.Label(frame_top, text="Mã hóa đơn:", font=("Times New Roman", 12, "bold"), bg="white").grid(row=0, column=0, sticky="w", pady=3)
        self.label_mahd = tk.Label(frame_top, text=ma_hd, font=("Times New Roman", 12), bg="white")
        self.label_mahd.grid(row=0, column=1, sticky="w", pady=3)

        # --- Hàng 2: Tên nhân viên ---
        tk.Label(frame_top, text="Tên nhân viên:", font=("Times New Roman", 12, "bold"), bg="white").grid(row=1, column=0, sticky="w", pady=3)
        self.label_tennv = tk.Label(frame_top, text=ten_nv, font=("Times New Roman", 12), bg="white")
        self.label_tennv.grid(row=1, column=1, sticky="w", pady=3)

        # --- Hàng 3: Ngày ---
        tk.Label(frame_top, text="Ngày:", font=("Times New Roman", 12, "bold"), bg="white").grid(row=2, column=0, sticky="w", pady=3)
        self.label_ngay = tk.Label(frame_top, text=ngay, font=("Times New Roman", 12), bg="white")
        self.label_ngay.grid(row=2, column=1, sticky="w", pady=3)

        # --- Hàng 4: Khách hàng ---
        tk.Label(frame_top, text="Khách hàng:", font=("Times New Roman", 12, "bold"), bg="white").grid(row=3, column=0, sticky="w", pady=3)
        self.label_tenkh = tk.Label(frame_top, text=ten_kh, font=("Times New Roman", 12), bg="white")
        self.label_tenkh.grid(row=3, column=1, sticky="w", pady=3)


        # ======= TIÊU ĐỀ CHI TIẾT =======
        tk.Label(win, text="Chi tiết sản phẩm", font=("Times New Roman", 14, "bold"), bg="white").pack(anchor="w", padx=15, pady=(10, 0))

        # ======= BẢNG =======
        frame_table = tk.Frame(win, bg="white")
        frame_table.pack(padx=15, pady=5, fill="x")

        tk.Label(frame_table, text="Tên Sản Phẩm", font=("Times New Roman", 12, "bold"), width=20, bg="white").grid(row=0, column=0)
        tk.Label(frame_table, text="SL", font=("Times New Roman", 12, "bold"), width=5, bg="white").grid(row=0, column=1)
        tk.Label(frame_table, text="Đơn giá", font=("Times New Roman", 12, "bold"), width=10, bg="white").grid(row=0, column=2)
        tk.Label(frame_table, text="Thành Tiền", font=("Times New Roman", 12, "bold"), width=12, bg="white").grid(row=0, column=3)

        # Đổ dữ liệu sản phẩm
        for i, (ten, sl, gia, tt) in enumerate(danh_sach, start=1):
            tk.Label(frame_table, text=ten, font=("Times New Roman", 12), bg="white").grid(row=i, column=0, sticky="w")
            tk.Label(frame_table, text=sl, font=("Times New Roman", 12), bg="white").grid(row=i, column=1)
            tk.Label(frame_table, text=gia, font=("Times New Roman", 12), bg="white").grid(row=i, column=2)
            tk.Label(frame_table, text=tt, font=("Times New Roman", 12), bg="white").grid(row=i, column=3)

        # ======= GẠCH NGANG =======
        tk.Frame(win, height=2, bg="black").pack(fill="x", padx=15, pady=10)

        # ======= TỔNG TIỀN =======
        frame_tong = tk.Frame(win, bg="white")
        frame_tong.pack(fill="x", padx=15)

        tk.Label(frame_tong, text="Khách thanh toán", font=("Times New Roman", 13), bg="white").pack(side="left")

        tk.Label(frame_tong, text=f"{tong_tien:,}đ", font=("Times New Roman", 13, "bold"), bg="white", fg="black").pack(side="right")


        # ======= NÚT ĐÓNG + LƯU =======
        frame_btn = tk.Frame(win, bg="white")
        frame_btn.pack(pady=25)

        tk.Button(frame_btn, text="Đóng", width=12, font=("Times New Roman", 14), bg="#BFBFBF", fg="black", command=win.destroy).pack(side="left", padx=20)

        tk.Button(frame_btn, text="Lưu", width=12, font=("Times New Roman", 14), bg="#00C2F3", fg="white", command=self.luu_hoa_don).pack(side="left", padx=20)

    def lay_ma_nhan_vien(self, ten_nv):
        try:
            conn = get_connection()
            cur = conn.cursor()

            sql = """SELECT manv FROM nhanvien WHERE TRIM(LOWER(hoten)) = TRIM(LOWER(%s))"""
            cur.execute(sql, (ten_nv,))
        
            result = cur.fetchone()
            conn.close()
            return result[0] if result else None
        except Exception as e:
            print("Lỗi SQL:", e)
            return None

        
    def lay_ma_khach_hang(self):
        try:
            txt = self.cb_kh.get()
            if " - " in txt:
                return txt.split(" - ")[0]   # lấy KH001
            return None
        except:
            return None
        
    def luu_hoa_don(self):
        try:
            import datetime
            ma_hd = self.label_mahd.cget("text")
            ngay_raw = self.label_ngay.cget("text")
            tongtien = self.tongtien_hd

            # --- LẤY NHÂN VIÊN ---
            raw_nv = self.cb_nv.get()
            if " - " not in raw_nv:
                messagebox.showerror("Lỗi", "Nhân viên không hợp lệ!")
                return
            manv = raw_nv.split(" - ")[0]

            # --- LẤY KHÁCH HÀNG ---
            raw_kh = self.cb_kh.get()
            if " - " not in raw_kh:
                messagebox.showerror("Lỗi", "Khách hàng không hợp lệ!")
                return
            makh = raw_kh.split(" - ")[0]

            # --- CHUYỂN NGÀY ---
            ngay = datetime.datetime.strptime(ngay_raw, "%d/%m/%Y").strftime("%Y-%m-%d")

            # KẾT NỐI DATABASE
            conn = get_connection()
            cur = conn.cursor()

            # Lưu HÓA ĐƠN
            sql_hd = """INSERT INTO HOADON (mahd, manv, makh, ngaylap, tongtien) VALUES (%s, %s, %s, %s, %s)"""
            cur.execute(sql_hd, (ma_hd, manv, makh, ngay, tongtien))

            # LƯU CHI TIẾT HÓA ĐƠN & TRỪ TỒN KHO
            sql_ct = """INSERT INTO CHITIETHD (mahd, mathuoc, soluong, dongia, thanhtien) VALUES (%s, %s, %s, %s, %s)"""

            for item in self.tree_chon.get_children():
                ten_sp, sl, gia, thanh_tien = self.tree_chon.item(item, "values")
                sl = int(sl)
                gia = int(gia.replace(" đ", "").replace(",", ""))
                thanh_tien = int(thanh_tien.replace(" đ", "").replace(",", ""))

                # --- Lấy mã thuốc ---
                cur.execute("SELECT mathuoc, soluongton FROM THUOC WHERE tenthuoc=%s", (ten_sp,))
                result = cur.fetchone()
                if not result:
                    messagebox.showerror("Lỗi", f"Không tìm thấy sản phẩm: {ten_sp}")
                    conn.rollback()
                    conn.close()
                    return

                ma_thuoc, ton_kho = result

                # --- Kiểm tra tồn kho ---
                if ton_kho < sl:
                    messagebox.showerror("Lỗi", f"Sản phẩm '{ten_sp}' chỉ còn {ton_kho} trong kho — không đủ để bán {sl}!")
                    conn.rollback()
                    conn.close()
                    return

                # --- Lưu chi tiết hóa đơn ---
                cur.execute(sql_ct, (ma_hd, ma_thuoc, sl, gia, thanh_tien))

                # --- Cập nhật tồn kho ---
                cur.execute("""UPDATE THUOC SET soluongton = soluongton - %s WHERE mathuoc = %s""", (sl, ma_thuoc))
            
            #Hoàn tất giao dịch
            conn.commit()
            conn.close()

            # Cập nhật lại danh sách sản phẩm (bên bán hàng)
            self.load_san_pham()

            #Cập nhật lại danh sách thuốc (ở tab "Thuốc")
            try:
                self.tree.delete(*self.tree.get_children())  # Xóa dữ liệu cũ trong TreeView thuốc
                self.load_data()  # Gọi lại hàm load_data() trong tab Thuốc
            except Exception as e:
                print("Không thể cập nhật bảng Thuốc:", e)

            # 🛒 Xóa giỏ hàng sau khi thanh toán
            for item in self.tree_chon.get_children():
                self.tree_chon.delete(item)
            self.lbl_tong_tien.config(text="0 đ")

            messagebox.showinfo("Thành công", "Lưu hóa đơn thành công!")
            try:
                self.tinh_bao_cao()  
            except:
                pass


        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể lưu hóa đơn!\n{e}")


    
    def get_makh(self):
        raw = self.cb_kh.get()
        if " - " in raw:
            return raw.split(" - ")[0].strip()  # Lấy "KH001"
        return None
    
#==================== GIAO DIỆN KHÁCH HÀNG ====================
    def giao_dien_khach_hang(self, frame):
        # ======= TIÊU ĐỀ =======
        lbl_title = tk.Label(frame, text="QUẢN LÝ KHÁCH HÀNG", font=("Times New Roman", 28, "bold"), bg="#D5F5E3", fg="black")
        lbl_title.pack(pady=15)

        # ======= FRAME NHẬP THÔNG TIN =======
        frame_form = tk.Frame(frame, bg="#B6F7D2", bd=2, relief="ridge")
        frame_form.place(relx=0.5, rely=0.25, anchor="center", width=800, height=200)

        # Tiêu đề nhỏ: Nhập thông tin, căn đúng vị trí
        lbl_section = tk.Label(frame_form, text="Nhập thông tin", font=("Times New Roman", 16, "bold"), bg="#B6F7D2", fg="black")
        lbl_section.grid(row=0, column=0, sticky="w", padx=10, pady=(8, 2))

        # ======= DÒNG 1 =======
        tk.Label(frame_form, text="Mã khách hàng:", font=("Times New Roman", 13, "bold"), bg="#B6F7D2").grid(row=1, column=0, padx=10, pady=5, sticky="e")
        self.entry_makh = tk.Entry(frame_form, font=("Times New Roman", 13), width=20)
        self.entry_makh.grid(row=1, column=1, pady=5)

        tk.Label(frame_form, text="Tên khách hàng:", font=("Times New Roman", 13, "bold"), bg="#B6F7D2").grid(row=1, column=2, padx=10, pady=5, sticky="e")
        self.entry_tenkh = tk.Entry(frame_form, font=("Times New Roman", 13), width=30)
        self.entry_tenkh.grid(row=1, column=3, pady=5)

        # ======= DÒNG 2 =======
        tk.Label(frame_form, text="Số điện thoại:", font=("Times New Roman", 13, "bold"), bg="#B6F7D2").grid(row=2, column=0, padx=10, pady=5, sticky="e")
        self.entry_sdt = tk.Entry(frame_form, font=("Times New Roman", 13), width=20)
        self.entry_sdt.grid(row=2, column=1, pady=5)

        tk.Label(frame_form, text="Địa chỉ:", font=("Times New Roman", 13, "bold"), bg="#B6F7D2").grid(row=2, column=2, padx=10, pady=5, sticky="e")
        self.entry_diachi = tk.Entry(frame_form, font=("Times New Roman", 13), width=30)
        self.entry_diachi.grid(row=2, column=3, pady=5)

        # ======= CÁC NÚT CHỨC NĂNG =======
        frame_btn = tk.Frame(frame_form, bg="#B6F7D2")
        frame_btn.grid(row=4, column=0, columnspan=4, pady=(20, 5))

        btn_style = {"font": ("Times New Roman", 13, "bold"), "width": 10, "height": 1, "bd": 0}

        tk.Button(frame_btn, text="Thêm", bg="#4CAF50", fg="black", command=self.them_khach_hang, **btn_style).pack(side="left", padx=10)
        tk.Button(frame_btn, text="Sửa", bg="#FFC107", fg="black", command=self.sua_khach_hang, **btn_style).pack(side="left", padx=10)
        tk.Button(frame_btn, text="Xóa", bg="#2196F3", fg="black", command=self.xoa_khach_hang, **btn_style).pack(side="left", padx=10)
        tk.Button(frame_btn, text="Lưu", bg="#E53935", fg="black", command=self.luu_khach_hang, **btn_style).pack(side="left", padx=10)
        # ======= BẢNG DỮ LIỆU =======
        frame_table = tk.Frame(frame, bg="#D5F5E3")
        frame_table.place(relx=0.5, rely=0.7, anchor="center", width=900, height=350)

        columns = ("makh", "tenkh", "sdt", "diachi")
        self.tree_kh = ttk.Treeview(frame_table, columns=columns, show="headings", height=8)

        # Tiêu đề cột
        self.tree_kh.heading("makh", text="Mã Khách Hàng")
        self.tree_kh.heading("tenkh", text="Tên Khách Hàng")
        self.tree_kh.heading("sdt", text="Số Điện Thoại")
        self.tree_kh.heading("diachi", text="Địa Chỉ")

        # Căn giữa và chia đều cột
        for col, w in zip(columns, [180, 240, 180, 240]):
            self.tree_kh.column(col, width=w, anchor="center")

        self.tree_kh.pack(fill="both", expand=True, padx=10, pady=5)
        self.tree_kh.bind("<<TreeviewSelect>>", self.chon_khach_hang)
        
        self.load_khach_hang_QLKH()
        

    def load_khach_hang_QLKH(self):
        try:
            if not hasattr(self, "tree_kh"):
                print(">>> WARNING: Treeview chưa sẵn sàng, bỏ qua load_khach_hang()")
                return
            conn = get_connection()  # Kết nối MySQL 
            cur = conn.cursor()

            # Câu SQL lấy toàn bộ dữ liệu
            cur.execute("SELECT makh, hoten, sodienthoai, diachi FROM khachhang ORDER BY makh")
            rows = cur.fetchall()

            # Xóa dữ liệu cũ trong Treeview trước khi đổ mới
            for item in self.tree_kh.get_children():
                self.tree_kh.delete(item)

            # Đổ dữ liệu vào Treeview
            for r in rows:
               self.tree_kh.insert("", "end", values=r)

            conn.close()

        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể tải dữ liệu khách hàng!\n{e}")

    def chon_khach_hang(self, event):
        # Lấy dòng được chọn
        selected_item = self.tree_kh.focus()
        if not selected_item:
            return

        values = self.tree_kh.item(selected_item, "values")
        if len(values) < 4:
            return

        # Gán dữ liệu vào các ô nhập
        self.entry_makh.delete(0, tk.END)
        self.entry_makh.insert(0, values[0])

        self.entry_tenkh.delete(0, tk.END)
        self.entry_tenkh.insert(0, values[1])

        self.entry_sdt.delete(0, tk.END)
        self.entry_sdt.insert(0, values[2])

        self.entry_diachi.delete(0, tk.END)
        self.entry_diachi.insert(0, values[3])

    def them_khach_hang(self):
        makh = self.entry_makh.get().strip()
        tenkh = self.entry_tenkh.get().strip()
        sdt = self.entry_sdt.get().strip()
        diachi = self.entry_diachi.get().strip()

        if not makh or not tenkh:
            messagebox.showwarning("Thiếu dữ liệu", "Vui lòng nhập Mã KH và Tên KH!")
            return
        
        # Kiểm tra trùng mã hoặc tên
        for child in self.tree_kh.get_children():
            values = self.tree_kh.item(child, "values")
            if makh.lower() == values[0].lower():
                messagebox.showwarning("Trùng dữ liệu", f"Mã khách hàng '{makh}' đã tồn tại!")
                return
            if tenkh.lower() == values[1].lower():
                messagebox.showwarning("Trùng dữ liệu", f"Tên khách hàng '{tenkh}' đã tồn tại!")
                return

        # Thêm vào Treeview
        self.tree_kh.insert("", "end", values=(makh, tenkh, sdt, diachi))
        messagebox.showinfo("Thành công", "Đã thêm khách hàng.")

    def sua_khach_hang(self):
        selected = self.tree_kh.focus()
        if not selected:
            messagebox.showwarning("Chọn dòng", "Vui lòng chọn 1 khách hàng để sửa.")
            return

        makh = self.entry_makh.get().strip()
        tenkh = self.entry_tenkh.get().strip()
        sdt = self.entry_sdt.get().strip()
        diachi = self.entry_diachi.get().strip()

        self.tree_kh.item(selected, values=(makh, tenkh, sdt, diachi))
        messagebox.showinfo("Thành công", "Đã sửa khách hàng.")
    
    def xoa_khach_hang(self):
        selected = self.tree_kh.focus()
        if not selected:
            messagebox.showwarning("Chọn dòng", "Vui lòng chọn 1 khách hàng để xóa.")
            return

        confirm = messagebox.askyesno("Xác nhận", "Bạn có chắc muốn xóa khách hàng này?")
        if confirm:
            self.tree_kh.delete(selected)
            messagebox.showinfo("Thành công", "Đã xóa khách hàng.")
    
    def luu_khach_hang(self):
        try:
            makh = self.entry_makh.get().strip()
            ten = self.entry_tenkh.get().strip()
            sdt = self.entry_sdt.get().strip()
            diachi = self.entry_diachi.get().strip()

            if not makh or not ten:
                messagebox.showwarning("Thiếu dữ liệu", "Vui lòng nhập đủ mã và tên khách hàng!")
                return

            conn = get_connection()
            cur = conn.cursor()

            # Kiểm tra KH đã tồn tại chưa
            cur.execute("SELECT COUNT(*) FROM khachhang WHERE makh=%s", (makh,))
            exists = cur.fetchone()[0] > 0

            if exists:
                # KH đã tồn tại -> cập nhật (không đổi mã)
                sql = "UPDATE khachhang SET hoten=%s, sodienthoai=%s, diachi=%s WHERE makh=%s"
                cur.execute(sql, (ten, sdt, diachi, makh))
            else:
                # KH mới -> thêm
                sql = "INSERT INTO khachhang (makh, hoten, sodienthoai, diachi) VALUES (%s, %s, %s, %s)"
                cur.execute(sql, (makh, ten, sdt, diachi))

            conn.commit()
            conn.close()

            self.load_khach_hang_QLKH()
            messagebox.showinfo("Thành công", "Lưu khách hàng thành công!")

        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể lưu khách hàng!\n{e}")

    def giao_dien_bao_cao(self, frame):
        # ======= TIÊU ĐỀ =======
        lbl_title = tk.Label(frame, text="Quản Lý Báo Cáo Thống Kê", font=("Times New Roman", 28, "bold"), bg="#C2FFB4", fg="black")
        lbl_title.pack(pady=20)

        # ======= FRAME CHÍNH CHỨA CÁC Ô =======
        frame_main = tk.Frame(frame, bg="#A9DFBF", bd=2, relief="ridge")
        frame_main.place(relx=0.5, rely=0.25, anchor="center", width=410, height=180)

        # ----- Combobox chọn ngày -----
        tk.Label(frame_main, text="", bg="#A9DFBF").grid(row=0, column=0, padx=5)
        self.cb_thoigian = ttk.Combobox(frame_main, values=["Hôm nay", "Tháng này", "Quý này", "Năm nay"], font=("Times New Roman", 13))
        self.cb_thoigian.set("Chọn")
        self.cb_thoigian.grid(row=0, column=1, padx=10, pady=10)

        # ----- Nút tính -----
        tk.Button(frame_main, text="Tính", font=("Times New Roman", 13, "bold"), bg="#D5F5E3", width=10, height=1, relief="ridge", command = self.tinh_bao_cao).grid(row=0, column=2, padx=10, pady=10)

        # ----- Khung Doanh thu -----
        frame_dt = tk.Frame(frame_main, bg="#D5F5E3", bd=1, relief="solid")
        frame_dt.grid(row=1, column=0, columnspan=2, padx=20, pady=10, ipadx=20, ipady=10, sticky="w")
        tk.Label(frame_dt, text="Doanh Thu", font=("Times New Roman", 15, "bold"), bg="#D5F5E3").pack()
        self.lbl_doanhthu = tk.Label(frame_dt, text="0đ", font=("Times New Roman", 16, "bold"), fg="red", bg="#D5F5E3")
        self.lbl_doanhthu.pack()

        # ----- Khung Lợi nhuận -----
        frame_ln = tk.Frame(frame_main, bg="#D5F5E3", bd=1, relief="solid")
        frame_ln.grid(row=1, column=2, padx=20, pady=10, ipadx=20, ipady=10, sticky="e")
        tk.Label(frame_ln, text="Lợi Nhuận", font=("Times New Roman", 15, "bold"), bg="#D5F5E3").pack()
        self.lbl_loinhuan = tk.Label(frame_ln, text="0đ", font=("Times New Roman", 16, "bold"), fg="red", bg="#D5F5E3")
        self.lbl_loinhuan.pack()

        # ======= BẢNG DỮ LIỆU =======
        frame_table = tk.Frame(frame, bg="#C2FFB4")
        frame_table.place(relx=0.5, rely=0.65, anchor="center", width=950, height=350)

        columns = ("mahd", "makh", "manv", "ngaylap", "tongtien")
        self.tree_bc = ttk.Treeview(frame_table, columns=columns, show="headings", height=8)

        # Tiêu đề cột
        self.tree_bc.heading("mahd", text="Mã HD")
        self.tree_bc.heading("makh", text="Mã khách hàng")
        self.tree_bc.heading("manv", text="Mã nhân viên")
        self.tree_bc.heading("ngaylap", text="Ngày lập")
        self.tree_bc.heading("tongtien", text="Tổng tiền")

        # Chia đều cột và căn giữa
        for col, w in zip(columns, [150, 180, 180, 180, 180]):
            self.tree_bc.column(col, width=w, anchor="center")

        self.tree_bc.pack(fill="both", expand=True, padx=10, pady=5)

    def tinh_bao_cao(self):
        import datetime
        from tkinter import messagebox
        conn = get_connection()
        cur = conn.cursor()

        loai = self.cb_thoigian.get()
        if loai == "Chọn":
            messagebox.showwarning("Cảnh báo", "Vui lòng chọn khoảng thời gian!")
            return

        # --- Xác định điều kiện thời gian ---
        today = datetime.date.today()
        if loai == "Hôm nay":
            dk = f"WHERE DATE(ngaylap) = '{today}'"
        elif loai == "Tháng này":
            dk = f"WHERE MONTH(ngaylap) = {today.month} AND YEAR(ngaylap) = {today.year}"
        elif loai == "Quý này":
            quarter = (today.month - 1)//3 + 1
            dk = f"WHERE QUARTER(ngaylap) = {quarter} AND YEAR(ngaylap) = {today.year}"
        elif loai == "Năm nay":
            dk = f"WHERE YEAR(ngaylap) = {today.year}"
        else:
            dk = ""

        # --- Lấy danh sách hóa đơn ---
        sql_hd = f"SELECT mahd, makh, manv, ngaylap, tongtien FROM hoadon {dk}"
        cur.execute(sql_hd)
        rows = cur.fetchall()

        # Hiển thị danh sách hóa đơn
        for item in self.tree_bc.get_children():
            self.tree_bc.delete(item)
        for r in rows:
            self.tree_bc.insert("", "end", values=r)

        # --- Tính tổng doanh thu ---
        sql_dt = f"SELECT SUM(tongtien) FROM hoadon {dk}"
        cur.execute(sql_dt)
        doanhthu = cur.fetchone()[0] or 0

        # --- Tính lợi nhuận ---
        sql_ln = f"""
        SELECT SUM(c.soluong * (t.dongiaban - t.dongianhap)) FROM chitiethd c
        JOIN hoadon h ON c.mahd = h.mahd
        JOIN thuoc t ON c.mathuoc = t.mathuoc {dk}"""
        cur.execute(sql_ln)
        loinhuan = cur.fetchone()[0] or 0

        # --- Hiển thị kết quả ---
        self.lbl_doanhthu.config(text=f"{doanhthu:,.0f}đ")
        self.lbl_loinhuan.config(text=f"{loinhuan:,.0f}đ")

        conn.close()

# ------------------ MAIN ------------------
if __name__ == "__main__":
    root = Tk()
    app = Login(root)
    root.mainloop()
