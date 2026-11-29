import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D


def bt_dang19_p2_b2_c10_hh8(self):
    def fmt_num(val):
        if isinstance(val, int):
            return str(val)
        if isinstance(val, float):
            if val.is_integer():
                return str(int(val))
            s = f"{val:.6f}".rstrip('0').rstrip('.')
            return s.replace('.', ',')
        if isinstance(val, Decimal):
            s = str(val.normalize())
            if 'E' in s or 'e' in s:
                s = f"{val:.6f}".rstrip('0').rstrip('.')
            return s.replace('.', ',')
        return str(val).replace('.', ',')

    def round_dec(val, digits=2):
        d = Decimal(str(val))
        fmt = '1' if digits == 0 else '0.' + '0' * digits
        return d.quantize(Decimal(fmt), rounding=ROUND_HALF_UP)

    def simp_sqrt(n):
        # Returns LaTeX string for sqrt(n) simplified: a\sqrt{b} or integer
        if n == 0:
            return "0"
        root = math.isqrt(n)
        if root * root == n:
            return str(root)
        outside = 1
        inside = n
        i = 2
        while i * i <= inside:
            while inside % (i * i) == 0:
                outside *= i
                inside //= (i * i)
            i += 1
        if outside == 1:
            return "\\sqrt{%s}" % inside
        return "%s\\sqrt{%s}" % (outside, inside)

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    # TikZ hình chóp tứ giác đều chuẩn (màu black, nét 1pt, điểm 1pt, font footnotesize)
    tikz_chop_tu_giac_deu = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A) at (0,0);\n"
        "\\coordinate (B) at (-1.5,-1.3);\n"
        "\\coordinate (C) at (2.8,-1.3);\n"
        "\\coordinate (D) at (4.3,0);\n"
        "\\coordinate (O) at (1.4,-0.65);\n"
        "\\coordinate (S) at (1.4,3.3);\n"
        "\\coordinate (H) at (3.55,-0.65);\n"
        "\\draw[line width=1pt] (S)--(B) (S)--(C) (S)--(D) (B)--(C)--(D) (S)--(H);\n"
        "\\draw[line width=1pt, dashed] (S)--(A) (A)--(B) (A)--(D) (A)--(C) (B)--(D) (S)--(O) (O)--(H);\n"
        "\\draw[line width=1pt] (1.4,-0.4) -- (1.65,-0.4) -- (1.65,-0.65);\n"
        "\\draw[line width=1pt] (3.42,-0.5) -- (3.62,-0.5) -- (3.73,-0.65);\n"
        "\\fill (A) circle (1pt) node[above left] {$A$};\n"
        "\\fill (B) circle (1pt) node[below left] {$B$};\n"
        "\\fill (C) circle (1pt) node[below right] {$C$};\n"
        "\\fill (D) circle (1pt) node[right] {$D$};\n"
        "\\fill (O) circle (1pt) node[below] {$O$};\n"
        "\\fill (S) circle (1pt) node[above] {$S$};\n"
        "\\fill (H) circle (1pt) node[below right] {$H$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    # TikZ hình chóp tam giác đều chuẩn
    tikz_chop_tam_giac_deu = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (B) at (0,0);\n"
        "\\coordinate (C) at (4.5,0);\n"
        "\\coordinate (A) at (1.6,-1.4);\n"
        "\\coordinate (I) at (3.05,-0.7);\n"
        "\\coordinate (H) at (2.03,-0.47);\n"
        "\\coordinate (S) at (2.03,3.2);\n"
        "\\draw[line width=1pt] (S)--(B) (S)--(A) (S)--(C) (B)--(A)--(C) (S)--(I);\n"
        "\\draw[line width=1pt, dashed] (B)--(C) (S)--(H) (B)--(I);\n"
        "\\fill (A) circle (1pt) node[below] {$A$};\n"
        "\\fill (B) circle (1pt) node[left] {$B$};\n"
        "\\fill (C) circle (1pt) node[right] {$C$};\n"
        "\\fill (H) circle (1pt) node[below left] {$H$};\n"
        "\\fill (I) circle (1pt) node[below right] {$I$};\n"
        "\\fill (S) circle (1pt) node[above] {$S$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    # TikZ khối ghép lập phương/hộp chữ nhật + chóp tứ giác đều
    tikz_khoi_ghep = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A1) at (0,0);\n"
        "\\coordinate (B1) at (-1.3,-1.1);\n"
        "\\coordinate (C1) at (2.5,-1.1);\n"
        "\\coordinate (D1) at (3.8,0);\n"
        "\\coordinate (A) at (0,2.2);\n"
        "\\coordinate (B) at (-1.3,1.1);\n"
        "\\coordinate (C) at (2.5,1.1);\n"
        "\\coordinate (D) at (3.8,2.2);\n"
        "\\coordinate (O) at (1.25,1.65);\n"
        "\\coordinate (S) at (1.25,4.8);\n"
        "\\draw[line width=1pt] (B1)--(C1)--(D1) (B1)--(B) (C1)--(C) (D1)--(D) (B)--(C)--(D) (S)--(B) (S)--(C) (S)--(D);\n"
        "\\draw[line width=1pt, dashed] (A1)--(B1) (A1)--(D1) (A1)--(A) (A)--(B) (A)--(D) (S)--(A) (A)--(C) (B)--(D) (S)--(O);\n"
        "\\fill (S) circle (1pt) node[above] {$S$};\n"
        "\\fill (O) circle (1pt) node[below] {$O$};\n"
        "\\fill (A) circle (1pt) node[left] {$A$};\n"
        "\\fill (B) circle (1pt) node[left] {$B$};\n"
        "\\fill (C) circle (1pt) node[right] {$C$};\n"
        "\\fill (D) circle (1pt) node[right] {$D$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    # TikZ cắt khối lập phương thành hình chóp tứ giác đều
    tikz_cat_lap_phuong = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A) at (0,0);\n"
        "\\coordinate (B) at (-1.4,-1.2);\n"
        "\\coordinate (C) at (2.8,-1.2);\n"
        "\\coordinate (D) at (4.2,0);\n"
        "\\coordinate (A1) at (0,3.2);\n"
        "\\coordinate (B1) at (-1.4,2.0);\n"
        "\\coordinate (C1) at (2.8,2.0);\n"
        "\\coordinate (D1) at (4.2,3.2);\n"
        "\\coordinate (S) at (1.4,2.6);\n"
        "\\draw[line width=1pt] (B)--(C)--(D) (B)--(B1) (C)--(C1) (D)--(D1) (A1)--(B1)--(C1)--(D1)--cycle (A1)--(C1) (B1)--(D1);\n"
        "\\draw[line width=1pt, dashed] (A)--(B) (A)--(D) (A)--(A1) (S)--(A) (S)--(B) (S)--(C) (S)--(D);\n"
        "\\fill (A) circle (1pt) node[above left] {$A$};\n"
        "\\fill (B) circle (1pt) node[below left] {$B$};\n"
        "\\fill (C) circle (1pt) node[below right] {$C$};\n"
        "\\fill (D) circle (1pt) node[right] {$D$};\n"
        "\\fill (A1) circle (1pt) node[above left] {$A'$};\n"
        "\\fill (B1) circle (1pt) node[left] {$B'$};\n"
        "\\fill (C1) circle (1pt) node[right] {$C'$};\n"
        "\\fill (D1) circle (1pt) node[above right] {$D'$};\n"
        "\\fill (S) circle (1pt) node[above] {$S$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    # TikZ hình khai triển từ tấm bìa vuông
    tikz_khai_trien = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (P1) at (-2,-2);\n"
        "\\coordinate (P2) at (2,-2);\n"
        "\\coordinate (P3) at (2,2);\n"
        "\\coordinate (P4) at (-2,2);\n"
        "\\coordinate (Q1) at (-0.7,-0.7);\n"
        "\\coordinate (Q2) at (0.7,-0.7);\n"
        "\\coordinate (Q3) at (0.7,0.7);\n"
        "\\coordinate (Q4) at (-0.7,0.7);\n"
        "\\coordinate (T1) at (0,-2);\n"
        "\\coordinate (T2) at (2,0);\n"
        "\\coordinate (T3) at (0,2);\n"
        "\\coordinate (T4) at (-2,0);\n"
        "\\draw[line width=1pt, dashed] (P1)--(P2)--(P3)--(P4)--cycle;\n"
        "\\draw[line width=1pt] (Q1)--(Q2)--(Q3)--(Q4)--cycle;\n"
        "\\draw[line width=1pt] (Q1)--(T1)--(Q2) (Q2)--(T2)--(Q3) (Q3)--(T3)--(Q4) (Q4)--(T4)--(Q1);\n"
        "\\fill (Q1) circle (1pt); \\fill (Q2) circle (1pt); \\fill (Q3) circle (1pt); \\fill (Q4) circle (1pt);\n"
        "\\fill (T1) circle (1pt); \\fill (T2) circle (1pt); \\fill (T3) circle (1pt); \\fill (T4) circle (1pt);\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    # Dạng 19 (Thực tế): Xây dựng cột trụ cổng bê tông gồm thân hộp chữ nhật và đầu chóp tứ giác đều
    # Đổi đơn vị cm sang m, dùng Decimal làm tròn chuẩn
    a_cm = random.choice([40, 50, 60])
    h_than_m = random.choice([2, 3])
    h_dau_cm = random.choice([30, 45, 60])

    a_m = Decimal(a_cm) / Decimal(100)
    h_dau_m = Decimal(h_dau_cm) / Decimal(100)
    S_day_m2 = a_m * a_m
    V_than = S_day_m2 * Decimal(h_than_m)
    V_dau = (S_day_m2 * h_dau_m) / Decimal(3)
    V_2tru = Decimal(2) * (V_than + V_dau)

    half_a_m = a_m / Decimal(2)
    d_sq_m = h_dau_m * h_dau_m + half_a_m * half_a_m
    d_m_approx = round_dec(math.sqrt(float(d_sq_m)), 2)
    S_son_than = Decimal(4) * a_m * Decimal(h_than_m)
    S_son_dau = Decimal(2) * a_m * d_m_approx
    S_son_tong = round_dec(S_son_than + S_son_dau, 2)
    S_son_sai = round_dec(S_son_tong + Decimal('0.50'), 2)

    a_m_str = fmt_num(a_m)
    h_dau_m_str = fmt_num(h_dau_m)
    V_than_str = fmt_num(V_than)
    V_dau_str = fmt_num(V_dau)
    V_2tru_str = fmt_num(V_2tru)
    d_m_str = fmt_num(d_m_approx)
    S_son_str = fmt_num(S_son_tong)
    S_son_sai_str = fmt_num(S_son_sai)

    nb_da_1_d = '\\True Thể tích phần thân trụ hình hộp chữ nhật là $%s$ $\\text{m}^3$' % V_than_str
    nb_da_1_s = 'Thể tích phần thân trụ hình hộp chữ nhật là $%s$ $\\text{m}^3$' % fmt_num(a_m * Decimal(h_than_m))
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        'Đổi $%s$ cm $= %s$ m.\\\\ '
        'Phần thân trụ là hình hộp chữ nhật có đáy vuông cạnh $%s$ m và chiều cao $%s$ m nên thể tích là:\\\\ '
        '$V_{\\text{thân}} = (%s)^2 \\cdot %s = %s$ ($\\text{m}^3$).'
        % (a_cm, a_m_str, a_m_str, h_than_m, a_m_str, h_than_m, V_than_str)
    )

    th_da_1_d = '\\True Thể tích phần đầu trụ hình chóp tứ giác đều là $%s$ $\\text{m}^3$' % V_dau_str
    th_da_1_s = 'Thể tích phần đầu trụ hình chóp tứ giác đều là $%s$ $\\text{m}^3$' % fmt_num(Decimal(3) * V_dau)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        'Đổi $%s$ cm $= %s$ m.\\\\ '
        'Thể tích phần đầu trụ hình chóp tứ giác đều là:\\\\ '
        '$V_{\\text{đầu}} = \\dfrac{1}{3} \\cdot (%s)^2 \\cdot %s = %s$ ($\\text{m}^3$).'
        % (h_dau_cm, h_dau_m_str, a_m_str, h_dau_m_str, V_dau_str)
    )

    vd_da_1_d = '\\True Nếu xây $2$ trụ cổng giống hệt nhau thì tổng thể tích bê tông cần dùng là $%s$ $\\text{m}^3$' % V_2tru_str
    vd_da_1_s = 'Nếu xây $2$ trụ cổng giống hệt nhau thì tổng thể tích bê tông cần dùng là $%s$ $\\text{m}^3$' % fmt_num(V_than + V_dau)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        'Thể tích bê tông của $1$ trụ cổng là: $V_{1\\text{ trụ}} = %s + %s = %s$ ($\\text{m}^3$).\\\\ '
        'Tổng thể tích bê tông cần dùng để xây $2$ trụ cổng giống hệt nhau là:\\\\ '
        '$V_{2\\text{ trụ}} = 2 \\cdot %s = %s$ ($\\text{m}^3$).'
        % (V_than_str, V_dau_str, fmt_num(V_than + V_dau), fmt_num(V_than + V_dau), V_2tru_str)
    )

    vdc_da_1_d = '\\True Người ta sơn phủ toàn bộ $4$ mặt bên của thân trụ và $4$ mặt bên của đầu trụ (không sơn đáy dưới và mặt tiếp giáp), làm tròn trung đoạn đến chữ số thập phân thứ hai thì tổng diện tích cần sơn cho $1$ trụ cổng là $%s$ $\\text{m}^2$' % S_son_str
    vdc_da_1_s = 'Người ta sơn phủ toàn bộ $4$ mặt bên của thân trụ và $4$ mặt bên của đầu trụ (không sơn đáy dưới và mặt tiếp giáp), làm tròn trung đoạn đến chữ số thập phân thứ hai thì tổng diện tích cần sơn cho $1$ trụ cổng là $%s$ $\\text{m}^2$' % S_son_sai_str
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        'Trung đoạn của phần đầu trụ hình chóp thỏa mãn $d = \\sqrt{(%s)^2 + (%s)^2} \\approx %s$ (m).\\\\ '
        'Diện tích xung quanh phần đầu trụ là $S_{xq(\\text{đầu})} = 2 \\cdot %s \\cdot %s = %s$ ($\\text{m}^2$).\\\\ '
        'Diện tích xung quanh phần thân trụ là $S_{xq(\\text{thân})} = 4 \\cdot %s \\cdot %s = %s$ ($\\text{m}^2$).\\\\ '
        'Tổng diện tích cần sơn cho $1$ trụ cổng là: $S_{\\text{sơn}} = %s + %s = %s$ ($\\text{m}^2$).'
        % (h_dau_m_str, fmt_num(half_a_m), d_m_str, a_m_str, d_m_str, fmt_num(S_son_dau), a_m_str, h_than_m, fmt_num(S_son_than), fmt_num(S_son_than), fmt_num(S_son_dau), S_son_str)
    )

    noidungcauhoi = (
        'Một trụ cổng nhà được đúc bằng bê tông đặc gồm hai phần: phần thân trụ bên dưới là hình hộp chữ nhật có đáy vuông cạnh $%s$ cm, '
        'chiều cao $%s$ m; phần đầu trụ bên trên có dạng hình chóp tứ giác đều với cạnh đáy $%s$ cm và chiều cao $%s$ cm.\n'
        '%s\n'
        'Xét tính đúng, sai của các khẳng định sau:'
        % (a_cm, h_than_m, a_cm, h_dau_cm, tikz_khoi_ghep)
    )

    # Lặp đến khi đáp án có từ 1 đến 3 mệnh đề đúng
    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)

        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        true_count = count_true_answers(answers)

        if 1 <= true_count <= 3:
            break

    # Gán lại vào list và xáo trộn từng ý
    list_nb_1 = [nb_da_1]
    list_nb_2 = [loigiai_nb_1]

    list_th_1 = [th_da_1]
    list_th_2 = [loigiai_th_1]

    list_vd_1 = [vd_da_1]
    list_vd_2 = [loigiai_vd_1]

    list_vdc_1 = [vdc_da_1]
    list_vdc_2 = [loigiai_vdc_1]

    combined_nb = list(zip(list_nb_1, list_nb_2))
    combined_th = list(zip(list_th_1, list_th_2))
    combined_vd = list(zip(list_vd_1, list_vd_2))
    combined_vdc = list(zip(list_vdc_1, list_vdc_2))

    random.shuffle(combined_nb)
    random.shuffle(combined_th)
    random.shuffle(combined_vd)
    random.shuffle(combined_vdc)

    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn đúng chuẩn @tf
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
        '\\choiceTFn \n'
        '{' + str(shuffled_answers_nb[0]) + '}\n'
        '{' + str(shuffled_answers_th[0]) + '}\n'
        '{' + str(shuffled_answers_vd[0]) + '}\n'
        '{' + str(shuffled_answers_vdc[0]) + '}\n'
        '\\loigiai{ \n'
        '\\begin{enumEX}[a)]{1} \n'
        '\\item ' + str(shuffled_solutions_nb[0]) + '\n'
        '\\item ' + str(shuffled_solutions_th[0]) + '\n'
        '\\item ' + str(shuffled_solutions_vd[0]) + '\n'
        '\\item ' + str(shuffled_solutions_vdc[0]) + '\n'
        '\\end{enumEX}} \n'
        '\\end{ex}\n \\end{minipage}\n\n'
    )
    return content
