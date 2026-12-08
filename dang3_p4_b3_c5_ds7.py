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
def bt_dang3_p4_b3_c5_ds7(self):
    # Dạng 3: So sánh tốc độ thay đổi tương đối với mức tăng tuyệt đối
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a1 = choice([30, 40, 50, 60])
        pct_a = choice([40, 50, 60, 80])
        da = int(a1 * pct_a // 100)
        a2 = a1 + da
        
        b1 = choice([120, 150, 160, 200])
        pct_b = choice([20, 25, 30])
        db = int(b1 * pct_b // 100)
        while db <= da:
            b1 += 50
            db = int(b1 * pct_b // 100)
        b2 = b1 + db
        
        y_top = ((b2 // 20) + 1) * 20
        def sy(v):
            return '%.2f' % (0.4 + 3.2 * v / y_top)
        
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt, ->] (0,0) -- (5.5,0) node[below] {Năm};\n'
            '\\draw[line width=1pt, ->] (0,0) -- (0,4.0) node[left] {Giá trị};\n'
            '\\draw[line width=1pt] (1.2,0.08) -- (1.2,-0.08) node[below] {$2021$};\n'
            '\\draw[line width=1pt] (3.6,0.08) -- (3.6,-0.08) node[below] {$2024$};\n'
            '\\coordinate (A1) at (1.2,%s);\n'
            '\\coordinate (A2) at (3.6,%s);\n'
            '\\coordinate (B1) at (1.2,%s);\n'
            '\\coordinate (B2) at (3.6,%s);\n'
            '\\draw[line width=1pt] (A1)--(A2);\n'
            '\\draw[line width=1pt, dashed] (B1)--(B2);\n'
            '\\fill (A1) circle (1pt) node[left] {$%s$};\n'
            '\\fill (A2) circle (1pt) node[right] {$%s$ (Đại lượng $A$)};\n'
            '\\fill (B1) circle (1pt) node[left] {$%s$};\n'
            '\\fill (B2) circle (1pt) node[right] {$%s$ (Đại lượng $B$)};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (sy(a1), sy(a2), sy(b1), sy(b2), a1, a2, b1, b2)
        
        noidungcauhoi = (
            '''Trên cùng một biểu đồ đoạn thẳng biểu diễn hai đại lượng $A$ và $B$ từ năm $2021$ đến năm $2024$ như hình vẽ:%s
- Đại lượng $A$ tăng từ $%s$ lên $%s$.\\\\*
- Đại lượng $B$ tăng từ $%s$ lên $%s$.\\\\*
Hãy chứng minh rằng mặc dù đoạn thẳng biểu diễn $B$ dốc hơn đoạn thẳng biểu diễn $A$ trên biểu đồ, nhưng tốc độ tăng trưởng theo tỉ lệ phần trăm của $A$ lại cao hơn $B$.'''
            % (tikz, a1, a2, b1, b2)
        )
        
        loigiai = (
            '''Mức tăng tuyệt đối của đại lượng $A$ từ năm $2021$ đến năm $2024$ là:\\\\*
$%s - %s = %s$ (đơn vị).\\\\*
Mức tăng tuyệt đối của đại lượng $B$ từ năm $2021$ đến năm $2024$ là:\\\\*
$%s - %s = %s$ (đơn vị).\\\\*
Vì $%s > %s$ nên trên cùng một hệ trục tọa độ của biểu đồ, đoạn thẳng biểu diễn đại lượng $B$ có độ cao chênh lệch lớn hơn, do đó dốc hơn đoạn thẳng biểu diễn $A$.\\\\*
Tuy nhiên, xét về tốc độ tăng trưởng tương đối theo tỉ lệ phần trăm:\\\\*
- Tỉ lệ phần trăm tăng của $A$ là: $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.\\\\*
- Tỉ lệ phần trăm tăng của $B$ là: $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.\\\\*
Vì $%s\\%% > %s\\%%$ nên tốc độ tăng trưởng theo tỉ lệ phần trăm của đại lượng $A$ cao hơn đại lượng $B$.'''
            % (
                a2, a1, da,
                b2, b1, db,
                db, da,
                da, a1, pct_a,
                db, b1, pct_b,
                pct_a, pct_b
            )
        )
        content = (
            '\\begin{minipage}{\\textwidth}\n'
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
            '\\end{ex}\n\\end{minipage}\n\n'
        )
        return content
