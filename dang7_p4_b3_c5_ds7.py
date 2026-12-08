# -*- coding: utf-8 -*-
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
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)
from sympy.abc import x, y, z, t
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings

def fmt_vn(val):
    if isinstance(val, Decimal):
        s = str(val)
    elif isinstance(val, float):
        s = ('%.6f' % val).rstrip('0').rstrip('.')
    else:
        s = str(val)
    return s.replace('.', ',')
def bt_dang7_p4_b3_c5_ds7(self):
    # Dạng 7: Tìm thời điểm hai đường biểu diễn cắt nhau dựa vào tính đều của biến thiên
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        vx = randint(4, 8)
        vy = randint(2, 5)
        t_cut = choice([3, 5])
        x0 = randint(40, 60)
        y0 = x0 + t_cut * (vx + vy)
        
        x_vals = [x0 + k * vx for k in [0, 2, 4, 6]]
        y_vals = [y0 - k * vy for k in [0, 2, 4, 6]]
        val_cut = x0 + t_cut * vx
        year_cut = 2020 + t_cut
        
        y_min = min(x_vals[0], y_vals[3]) - 5
        y_max = max(x_vals[3], y_vals[0]) + 5
        span = y_max - y_min
        def sy(v):
            return '%.2f' % (0.4 + 3.2 * (v - y_min) / span)
        
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt, ->] (0,0) -- (6.0,0) node[below] {Năm};\n'
            '\\draw[line width=1pt, ->] (0,0) -- (0,4.0) node[left] {Giá trị};\n'
            '\\foreach \\x/\\yr in {1/2020, 2.3/2022, 3.6/2024, 4.9/2026}{\n'
            '  \\draw[line width=1pt] (\\x,0.08) -- (\\x,-0.08) node[below] {\\yr};\n'
            '}\n'
            '\\coordinate (X1) at (1,%s); \\coordinate (X2) at (2.3,%s);\n'
            '\\coordinate (X3) at (3.6,%s); \\coordinate (X4) at (4.9,%s);\n'
            '\\coordinate (Y1) at (1,%s); \\coordinate (Y2) at (2.3,%s);\n'
            '\\coordinate (Y3) at (3.6,%s); \\coordinate (Y4) at (4.9,%s);\n'
            '\\draw[line width=1pt] (X1)--(X2)--(X3)--(X4);\n'
            '\\draw[line width=1pt, dashed] (Y1)--(Y2)--(Y3)--(Y4);\n'
            '\\fill (X1) circle (1pt) node[below] {$%s$};\n'
            '\\fill (X2) circle (1pt) node[below] {$%s$};\n'
            '\\fill (X3) circle (1pt) node[above] {$%s$};\n'
            '\\fill (X4) circle (1pt) node[above right] {$%s$ ($X$)};\n'
            '\\fill (Y1) circle (1pt) node[above] {$%s$};\n'
            '\\fill (Y2) circle (1pt) node[above] {$%s$};\n'
            '\\fill (Y3) circle (1pt) node[below] {$%s$};\n'
            '\\fill (Y4) circle (1pt) node[below right] {$%s$ ($Y$)};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (
            sy(x_vals[0]), sy(x_vals[1]), sy(x_vals[2]), sy(x_vals[3]),
            sy(y_vals[0]), sy(y_vals[1]), sy(y_vals[2]), sy(y_vals[3]),
            x_vals[0], x_vals[1], x_vals[2], x_vals[3],
            y_vals[0], y_vals[1], y_vals[2], y_vals[3]
        )
        
        noidungcauhoi = (
            '''Biểu đồ đoạn thẳng kép dưới đây biểu diễn giá trị của hai đại lượng $X$ và $Y$ tại các mốc năm $2020, 2022, 2024, 2026$:%s
- Đại lượng $X$ có giá trị lần lượt là $%s$; $%s$; $%s$; $%s$.\\\\*
- Đại lượng $Y$ có giá trị lần lượt là $%s$; $%s$; $%s$; $%s$.\\\\*
Dựa vào quy luật biến thiên đều theo từng năm của hai đại lượng, hãy xác định hai đường biểu diễn $X$ và $Y$ cắt nhau tại năm nào và giá trị tại giao điểm đó là bao nhiêu?'''
            % (
                tikz,
                x_vals[0], x_vals[1], x_vals[2], x_vals[3],
                y_vals[0], y_vals[1], y_vals[2], y_vals[3]
            )
        )
        
        loigiai = (
            '''Quan sát các mốc thời gian cách nhau $2$ năm một lần, ta tính tốc độ thay đổi trung bình mỗi năm của từng đại lượng:\\\\*
- Mỗi năm đại lượng $X$ tăng thêm: $(%s - %s) : 2 = %s$ (đơn vị/năm).\\\\*
- Mỗi năm đại lượng $Y$ giảm đi: $(%s - %s) : 2 = %s$ (đơn vị/năm).\\\\*
Tại năm $2020$, giá trị của $Y$ lớn hơn $X$ là: $%s - %s = %s$ (đơn vị).\\\\*
Mỗi năm khoảng cách giữa hai đại lượng rút ngắn được: $%s + %s = %s$ (đơn vị).\\\\*
Thời gian kể từ năm $2020$ để hai đại lượng có giá trị bằng nhau là: $%s : %s = %s$ (năm).\\\\*
Vậy hai đường biểu diễn cắt nhau vào năm $2020 + %s = %s$.\\\\*
Giá trị của hai đại lượng tại giao điểm đó là: $%s + %s \\cdot %s = %s$.'''
            % (
                x_vals[1], x_vals[0], vx,
                y_vals[0], y_vals[1], vy,
                y_vals[0], x_vals[0], y_vals[0] - x_vals[0],
                vx, vy, vx + vy,
                y_vals[0] - x_vals[0], vx + vy, t_cut,
                t_cut, year_cut,
                x_vals[0], t_cut, vx, val_cut
            )
        )
        content = (
            '\\begin{minipage}{\\textwidth}\n'
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
            '\\end{ex}\n\\end{minipage}\n\n'
        )
        return content
