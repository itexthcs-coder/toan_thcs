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
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
from mpl_toolkits.mplot3d import Axes3D

def bt_dang13_p4_b3_c5_ds8(self):
    # Dạng 13: Phân tích biểu đồ cột kép về kết quả học tập của học sinh khối 8
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        def fmt_int(n):
            return "{:,}".format(n).replace(",", "\\,")

        def fmt_pct_pair(num, den):
            exact = Decimal(num * 100) / Decimal(den)
            rounded = exact.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
            op = '=' if exact == rounded else '\\approx'
            s = str(rounded)
            if exact == rounded and '.' in s:
                s = s.rstrip('0').rstrip('.')
            return rounded, op, s.replace('.', ',')

        while True:
            s_a = random.randint(36, 44)
            s_b = random.randint(36, 44)
            s_c = random.randint(36, 44)
            s_d = random.randint(36, 44)
            g_a, t_a = random.randint(10, 16), random.randint(15, 22)
            g_b, t_b = random.randint(10, 16), random.randint(15, 22)
            g_c, t_c = random.randint(10, 16), random.randint(15, 22)
            g_d, t_d = random.randint(10, 16), random.randint(15, 22)
            if not (g_a + t_a < s_a and g_b + t_b < s_b and g_c + t_c < s_c and g_d + t_d < s_d):
                continue
            r_a, op_a, str_a = fmt_pct_pair(g_a + t_a, s_a)
            r_b, op_b, str_b = fmt_pct_pair(g_b + t_b, s_b)
            r_c, op_c, str_c = fmt_pct_pair(g_c + t_c, s_c)
            r_d, op_d, str_d = fmt_pct_pair(g_d + t_d, s_d)
            rates = [r_a, r_b, r_c, r_d]
            max_r = max(rates)
            if rates.count(max_r) == 1:
                break

        names = ['8\\text{A}', '8\\text{B}', '8\\text{C}', '8\\text{D}']
        strs = [str_a, str_b, str_c, str_d]
        idx_max = rates.index(max_r)
        best_cls = names[idx_max]
        best_str = strs[idx_max]

        tong_g = g_a + g_b + g_c + g_d
        tong_t = t_a + t_b + t_c + t_d
        thuong_g = random.choice([120000, 150000, 180000, 200000])
        thuong_t = random.choice([80000, 100000, 120000])
        if thuong_t >= thuong_g:
            thuong_t = 100000
        tien_g = tong_g * thuong_g
        tien_t = tong_t * thuong_t
        tong_tien = tien_g + tien_t

        yg = [round(v / 6.0, 2) for v in [g_a, g_b, g_c, g_d]]
        yt = [round(v / 6.0, 2) for v in [t_a, t_b, t_c, t_d]]

        tikz_code = (
            '\\begin{center}\n' +
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n' +
            '\\draw[line width=1pt, ->] (0,0) -- (7.8,0) node[below] {Lớp};\n' +
            '\\draw[line width=1pt, ->] (0,0) -- (0,4.2) node[left] {Số học sinh};\n' +
            '\\node[below left] at (0,0) {$0$};\n' +
            '\\draw[line width=1pt, fill=black!15] (0.5,0) rectangle (1.1,%s); \\node[above] at (0.8,%s) {$%s$};\n' % (yg[0], yg[0], g_a) +
            '\\draw[line width=1pt, fill=black!45] (1.1,0) rectangle (1.7,%s); \\node[above] at (1.4,%s) {$%s$};\n' % (yt[0], yt[0], t_a) +
            '\\node[below] at (1.1,0) {$8\\text{A}$};\n' +
            '\\draw[line width=1pt, fill=black!15] (2.3,0) rectangle (2.9,%s); \\node[above] at (2.6,%s) {$%s$};\n' % (yg[1], yg[1], g_b) +
            '\\draw[line width=1pt, fill=black!45] (2.9,0) rectangle (3.5,%s); \\node[above] at (3.2,%s) {$%s$};\n' % (yt[1], yt[1], t_b) +
            '\\node[below] at (2.9,0) {$8\\text{B}$};\n' +
            '\\draw[line width=1pt, fill=black!15] (4.1,0) rectangle (4.7,%s); \\node[above] at (4.4,%s) {$%s$};\n' % (yg[2], yg[2], g_c) +
            '\\draw[line width=1pt, fill=black!45] (4.7,0) rectangle (5.3,%s); \\node[above] at (5.0,%s) {$%s$};\n' % (yt[2], yt[2], t_c) +
            '\\node[below] at (4.7,0) {$8\\text{C}$};\n' +
            '\\draw[line width=1pt, fill=black!15] (5.9,0) rectangle (6.5,%s); \\node[above] at (6.2,%s) {$%s$};\n' % (yg[3], yg[3], g_d) +
            '\\draw[line width=1pt, fill=black!45] (6.5,0) rectangle (7.1,%s); \\node[above] at (6.8,%s) {$%s$};\n' % (yt[3], yt[3], t_d) +
            '\\node[below] at (6.5,0) {$8\\text{D}$};\n' +
            '\\draw[line width=1pt, fill=black!15] (7.6,3.2) rectangle (8.0,3.5) node[right, yshift=-4pt] {HS Giỏi};\n' +
            '\\draw[line width=1pt, fill=black!45] (7.6,2.4) rectangle (8.0,2.7) node[right, yshift=-4pt] {HS Tiên tiến};\n' +
            '\\end{tikzpicture}\n' +
            '\\end{center}'
        )

        noidungcauhoi = ('Biểu đồ cột kép dưới đây biểu diễn số học sinh đạt danh hiệu Học sinh Giỏi và Học sinh Tiên tiến của bốn lớp khối $8$ (sĩ số các lớp lần lượt là $8\\text{A}: %s$ em; $8\\text{B}: %s$ em; $8\\text{C}: %s$ em; $8\\text{D}: %s$ em):\n' % (s_a, s_b, s_c, s_d) +
                         tikz_code + '\n' +
                         'a) Tính tỉ lệ phần trăm học sinh đạt danh hiệu (bao gồm cả Giỏi và Tiên tiến) trên tổng sĩ số của từng lớp (làm tròn đến chữ số thập phân thứ hai). Lớp nào có tỉ lệ học sinh đạt danh hiệu cao nhất?\\\\' +
                         'b) Nhà trường dự định khen thưởng $%s$ đồng cho mỗi Học sinh Giỏi và $%s$ đồng cho mỗi Học sinh Tiên tiến. Tính tổng kinh phí khen thưởng dành cho cả khối $8$.' % (fmt_int(thuong_g), fmt_int(thuong_t)))

        loigiai = ('\\begin{enumEX}[a)]{1}\n' +
                   '\\item Tỉ lệ phần trăm học sinh đạt danh hiệu của từng lớp là:\\\\' +
                   '- Lớp $8\\text{A}$: $\\dfrac{%s + %s}{%s} \\cdot 100\\%% = \\dfrac{%s}{%s} \\cdot 100\\%% %s %s\\%%$.\\\\' % (g_a, t_a, s_a, g_a + t_a, s_a, op_a, str_a) +
                   '- Lớp $8\\text{B}$: $\\dfrac{%s + %s}{%s} \\cdot 100\\%% = \\dfrac{%s}{%s} \\cdot 100\\%% %s %s\\%%$.\\\\' % (g_b, t_b, s_b, g_b + t_b, s_b, op_b, str_b) +
                   '- Lớp $8\\text{C}$: $\\dfrac{%s + %s}{%s} \\cdot 100\\%% = \\dfrac{%s}{%s} \\cdot 100\\%% %s %s\\%%$.\\\\' % (g_c, t_c, s_c, g_c + t_c, s_c, op_c, str_c) +
                   '- Lớp $8\\text{D}$: $\\dfrac{%s + %s}{%s} \\cdot 100\\%% = \\dfrac{%s}{%s} \\cdot 100\\%% %s %s\\%%$.\\\\' % (g_d, t_d, s_d, g_d + t_d, s_d, op_d, str_d) +
                   'Vậy lớp $%s$ có tỉ lệ học sinh đạt danh hiệu cao nhất ($%s\\%%$).\n' % (best_cls, best_str) +
                   '\\item Tổng số Học sinh Giỏi toàn khối là: $%s + %s + %s + %s = %s$ (học sinh).\\\\' % (g_a, g_b, g_c, g_d, tong_g) +
                   'Tổng số Học sinh Tiên tiến toàn khối là: $%s + %s + %s + %s = %s$ (học sinh).\\\\' % (t_a, t_b, t_c, t_d, tong_t) +
                   'Tổng kinh phí khen thưởng dành cho cả khối $8$ là:\n' +
                   '$$%s \\cdot %s + %s \\cdot %s = %s + %s = %s \\text{ (đồng)}.$$\n' % (tong_g, fmt_int(thuong_g), tong_t, fmt_int(thuong_t), fmt_int(tien_g), fmt_int(tien_t), fmt_int(tong_tien)) +
                   '\\end{enumEX}')

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
