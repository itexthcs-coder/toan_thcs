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

def bt_dang17_p4_b3_c5_ds8(self):
    # Dạng 17: Phân tích biểu đồ đoạn thẳng quãng đường - thời gian của hai phương tiện chuyển động
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # (ab, v1, v2, dt_hours) -> exact clean meeting time and arrival times
        scenarios = [
            (36, 12, 18, Decimal('0.5')),
            (48, 12, 16, Decimal('0.5')),
            (48, 12, 24, Decimal('1.0')),
            (60, 15, 20, Decimal('0.5')),
            (60, 15, 30, Decimal('1.0')),
            (40, 10, 20, Decimal('1.0')),
            (30, 10, 15, Decimal('0.5')),
            (45, 15, 30, Decimal('0.5')),
            (54, 18, 27, Decimal('0.5')),
            (42, 14, 21, Decimal('0.5')),
            (24, 8, 12, Decimal('0.5')),
            (72, 18, 24, Decimal('0.5')),
        ]
        ab, v1, v2, dt = random.choice(scenarios)
        t1 = Decimal(ab) / Decimal(v1)
        t2 = Decimal(ab) / Decimal(v2)
        t_meet = (Decimal(v2) * dt) / Decimal(v2 - v1)
        d_meet = int(Decimal(v1) * t_meet)
        t_arr2 = dt + t2

        def fmt_time(hours_from_7):
            total_mins = int(hours_from_7 * 60)
            h = 7 + total_mins // 60
            m = total_mins % 60
            return '%d\\text{h}%02d' % (h, m)

        def fmt_vn(d):
            s = str(d)
            if '.' in s:
                s = s.rstrip('0').rstrip('.')
            return s.replace('.', ',')

        def fmt_dur_text(d):
            total_mins = int(d * 60)
            h = total_mins // 60
            m = total_mins % 60
            if m == 0:
                return '%d\\text{ giờ}' % h
            return '%d\\text{ giờ } %d\\text{ phút}' % (h, m)

        s_start2 = fmt_time(dt)
        s_meet = fmt_time(t_meet)
        s_arr2 = fmt_time(t_arr2)
        s_arr1 = fmt_time(t1)

        x_start2 = round(float(dt / t1) * 6.0, 2)
        x_meet = round(float(t_meet / t1) * 6.0, 2)
        x_arr2 = round(float(t_arr2 / t1) * 6.0, 2)
        y_meet = round((d_meet / float(ab)) * 3.6, 2)

        dt_str = fmt_vn(dt)
        t1_str = fmt_vn(t1)
        t2_str = fmt_vn(t2)
        t_meet_str = fmt_vn(t_meet)
        v2_dt_str = fmt_vn(Decimal(v2) * dt)
        dv = v2 - v1

        tikz_code = (
            '\\begin{center}\n' +
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n' +
            '\\draw[line width=1pt, ->] (0,0) -- (6.8,0) node[below] {Thời điểm};\n' +
            '\\draw[line width=1pt, ->] (0,0) -- (0,4.0) node[left] {Quãng đường ($\\text{km}$)};\n' +
            '\\node[below left] at (0,0) {$0$};\n' +
            '\\coordinate (A1) at (0,0); \\coordinate (B1) at (6.0,3.6);\n' +
            '\\coordinate (A2) at (%s,0); \\coordinate (B2) at (%s,3.6);\n' % (x_start2, x_arr2) +
            '\\draw[line width=1pt] (A1)--(B1);\n' +
            '\\draw[line width=1pt, dashed] (A2)--(B2);\n' +
            '\\fill (A1) circle (1pt) (B1) circle (1pt) (A2) circle (1pt) (B2) circle (1pt) (%s,%s) circle (1pt);\n' % (x_meet, y_meet) +
            '\\node[below] at (0,0) {$7\\text{h}00$};\n' +
            '\\node[below] at (%s,0) {$%s$};\n' % (x_start2, s_start2) +
            '\\node[below] at (%s,0) {$%s$};\n' % (x_meet, s_meet) +
            '\\node[below] at (%s,0) {$%s$};\n' % (x_arr2, s_arr2) +
            '\\node[below] at (6.0,0) {$%s$};\n' % s_arr1 +
            '\\node[left] at (0,3.6) {$%s$};\n' % ab +
            '\\draw[line width=1pt] (6.8,2.8) -- (7.5,2.8) node[right] {Người thứ nhất};\n' +
            '\\draw[line width=1pt, dashed] (6.8,2.1) -- (7.5,2.1) node[right] {Người thứ hai};\n' +
            '\\end{tikzpicture}\n' +
            '\\end{center}'
        )

        noidungcauhoi = ('Trên cùng một hệ trục tọa độ biểu diễn đồ thị quãng đường – thời gian của hai người đi xe đạp từ địa điểm $A$ đến địa điểm $B$ cách nhau $%s\\text{ km}$: người thứ nhất xuất phát lúc $7\\text{h}00$, đi đều và đến $B$ lúc $%s$; người thứ hai xuất phát lúc $%s$, đi đều với vận tốc $%s\\text{ km/h}$ không nghỉ cho đến khi tới $B$:\n' % (ab, s_arr1, s_start2, v2) +
                         tikz_code + '\n' +
                         'a) Xác định thời điểm người thứ hai đến $B$ và tính vận tốc của người thứ nhất.\\\\' +
                         'b) Dựa vào đồ thị đoạn thẳng của hai người, xác định thời điểm hai đường biểu diễn cắt nhau (tức là thời điểm người thứ hai đuổi kịp người thứ nhất) và vị trí gặp nhau cách $A$ bao nhiêu ki-lô-mét.')

        loigiai = ('\\begin{enumEX}[a)]{1}\n' +
                   '\\item Thời gian người thứ hai đi hết quãng đường $AB$ dài $%s\\text{ km}$ là: $\\dfrac{%s}{%s} = %s$ (giờ).\\\\' % (ab, ab, v2, t2_str) +
                   'Vì xuất phát lúc $%s$ nên người thứ hai đến $B$ lúc: $%s + %s = %s$.\\\\' % (s_start2, s_start2, fmt_dur_text(t2), s_arr2) +
                   'Thời gian người thứ nhất đi hết quãng đường $AB$ là: $%s - 7\\text{h}00 = %s$ (giờ).\\\\' % (s_arr1, t1_str) +
                   'Vận tốc của người thứ nhất là: $\\dfrac{%s}{%s} = %s\\text{ (km/h)}$.\n' % (ab, t1_str, v1) +
                   '\\item Gọi $t$ (giờ) là thời gian di chuyển của người thứ nhất tính từ lúc $7\\text{h}00$ đến khi hai người gặp nhau ($t > %s$).\\\\' % dt_str +
                   'Khi đó thời gian di chuyển của người thứ hai là $t - %s$ (giờ). Tại thời điểm gặp nhau, quãng đường hai người đi được bằng nhau nên:\n' % dt_str +
                   '$$%st = %s(t - %s) \\Leftrightarrow %st = %st - %s \\Leftrightarrow %st = %s \\Leftrightarrow t = %s \\text{ (giờ)}.$$\n' % (v1, v2, dt_str, v1, v2, v2_dt_str, dv, v2_dt_str, t_meet_str) +
                   'Vậy hai đường biểu diễn cắt nhau lúc $7\\text{h}00 + %s = %s$ và vị trí gặp nhau cách $A$ là: $%s \\cdot %s = %s\\text{ (km)}$.\n' % (fmt_dur_text(t_meet), s_meet, v1, t_meet_str, d_meet) +
                   '\\end{enumEX}')

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
