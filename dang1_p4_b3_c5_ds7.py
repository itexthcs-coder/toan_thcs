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
def bt_dang1_p4_b3_c5_ds7(self):
    # Dạng 1: Tìm giá trị ẩn trên biểu đồ thông qua số trung bình cộng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        v1 = randint(10, 18)
        d1 = randint(3, 7)
        v2 = v1 + d1
        d2 = randint(3, 7)
        while d2 == d1:
            d2 = randint(3, 7)
        x_val = v2 + d2
        d3 = randint(2, 6)
        while d3 in (d1, d2):
            d3 = randint(2, 6)
        v4 = x_val + d3
        d4 = randint(2, 6)
        while d4 in (d1, d2, d3):
            d4 = randint(2, 6)
        v5 = v4 + d4
        tong = v1 + v2 + x_val + v4 + v5
        tb = Decimal(tong) / Decimal(5)
        tb_str = fmt_vn(tb)
        
        diffs = [(1, 2, d1), (2, 3, d2), (3, 4, d3), (4, 5, d4)]
        max_item = max(diffs, key=lambda item: item[2])
        m1, m2, max_d = max_item
        
        y_min = (v1 // 5) * 5
        y_max = ((v5 // 5) + 1) * 5
        span = y_max - y_min
        def sy(v):
            return '%.2f' % (0.5 + 3.0 * (v - y_min) / span)
        
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt, ->] (0,0) -- (6.2,0) node[below] {Mốc thời gian};\n'
            '\\draw[line width=1pt, ->] (0,0) -- (0,4.0) node[left] {Giá trị $y$};\n'
            '\\foreach \\x/\\lbl in {1/$t_1$, 2/$t_2$, 3/$t_3$, 4/$t_4$, 5/$t_5$}{\n'
            '  \\draw[line width=1pt] (\\x,0.08) -- (\\x,-0.08) node[below] {\\lbl};\n'
            '}\n'
            '\\coordinate (P1) at (1,%s);\n'
            '\\coordinate (P2) at (2,%s);\n'
            '\\coordinate (P3) at (3,%s);\n'
            '\\coordinate (P4) at (4,%s);\n'
            '\\coordinate (P5) at (5,%s);\n'
            '\\draw[line width=1pt] (P1)--(P2)--(P3)--(P4)--(P5);\n'
            '\\fill (P1) circle (1pt) node[above left] {$%s$};\n'
            '\\fill (P2) circle (1pt) node[above left] {$%s$};\n'
            '\\fill (P3) circle (1pt) node[above left] {$x$};\n'
            '\\fill (P4) circle (1pt) node[above left] {$%s$};\n'
            '\\fill (P5) circle (1pt) node[above left] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (sy(v1), sy(v2), sy(x_val), sy(v4), sy(v5), v1, v2, v4, v5)
        
        noidungcauhoi = (
            '''Cho biểu đồ đoạn thẳng biểu diễn giá trị của đại lượng $y$ tại $5$ mốc thời gian $t_1, t_2, t_3, t_4, t_5$ lần lượt là $%s$; $%s$; $x$; $%s$; $%s$ như hình vẽ dưới đây.%s
Biết rằng giá trị trung bình của đại lượng $y$ qua cả $5$ mốc thời gian là $%s$. Hãy tìm $x$ và xác định đoạn thẳng nối hai mốc thời gian liên tiếp nào có độ dốc lớn nhất.'''
            % (v1, v2, v4, v5, tikz, tb_str)
        )
        
        loigiai = (
            '''Tổng giá trị của đại lượng $y$ qua cả $5$ mốc thời gian là:\\\\*
$%s \\cdot 5 = %s$.\\\\*
Giá trị của $x$ tại mốc thời gian $t_3$ là:\\\\*
$x = %s - (%s + %s + %s + %s) = %s - %s = %s$.\\\\*
Ta tính mức tăng của đại lượng $y$ giữa các cặp mốc thời gian liên tiếp:\\\\*
- Từ $t_1$ đến $t_2$: $%s - %s = %s$;\\\\*
- Từ $t_2$ đến $t_3$: $%s - %s = %s$;\\\\*
- Từ $t_3$ đến $t_4$: $%s - %s = %s$;\\\\*
- Từ $t_4$ đến $t_5$: $%s - %s = %s$.\\\\*
Vì $%s$ là mức tăng lớn nhất nên đoạn thẳng nối hai mốc thời gian liên tiếp $t_%s$ và $t_%s$ có độ dốc lớn nhất.'''
            % (
                tb_str, tong,
                tong, v1, v2, v4, v5, tong, v1 + v2 + v4 + v5, x_val,
                v2, v1, d1,
                x_val, v2, d2,
                v4, x_val, d3,
                v5, v4, d4,
                max_d, m1, m2
            )
        )
        content = (
            '\\begin{minipage}{\\textwidth}\n'
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
            '\\end{ex}\n\\end{minipage}\n\n'
        )
        return content
