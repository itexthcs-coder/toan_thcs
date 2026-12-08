# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational, expand, simplify, integrate
import random
import math
from fractions import Fraction as frac
from random import randint, choice, shuffle, sample
from PyQt5.QtGui import QTextCursor, QFont, QIcon, QTextDocument, QPixmap, QBrush, QColor, QPainter, QPen
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal, QPropertyAnimation, pyqtProperty
import hashlib
import uuid
import os
from sympy import Eq, solve, Lt, simplify, collect
import numpy as np
from math import factorial, degrees
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar, QComboBox, QSpinBox, QHBoxLayout, QTableWidget, QTableWidgetItem, QSplashScreen, QStackedWidget, QScrollArea, QSlider, QDoubleSpinBox, QGroupBox
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
from collections import Counter
import itertools
from itertools import combinations
from functools import wraps
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

def fmt_vn(val, dec_places=None):
    if dec_places is not None:
        d = Decimal(str(val)).quantize(Decimal('1.' + '0'*dec_places if dec_places > 0 else '1'), rounding=ROUND_HALF_UP)
        s = str(d)
    else:
        if isinstance(val, int) or (isinstance(val, float) and val.is_integer()):
            return str(int(val))
        s = str(val)
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def fmt_int_space(n):
    return "{:,}".format(int(n)).replace(",", "\\,")

def bt_dang1_p4_b2_c5_ds7(self):
    # Dạng 1: Tìm ẩn số phần trăm qua tổng 100% và xác định nhóm chiếm tỉ lệ lớn nhất
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            x_val = random.randint(12, 22)
            c_pct = random.choice([15, 20, 25, 30])
            a_coef = 2
            b_coef = 3
            rem = 100 - 6 * x_val - c_pct
            a0 = random.randint(2, 12)
            b0 = a0 - rem
            if b0 > 0 and (b_coef * x_val - b0) > 5:
                pA = a_coef * x_val + a0
                pB = b_coef * x_val - b0
                pC = c_pct
                pD = x_val
                vals = {'A': pA, 'B': pB, 'C': pC, 'D': pD}
                max_val = max(vals.values())
                if list(vals.values()).count(max_val) == 1:
                    max_grp = [k for k, v in vals.items() if v == max_val][0]
                    break

        ang1 = 90 - pA * 3.6
        ang2 = ang1 - pB * 3.6
        ang3 = ang2 - pC * 3.6
        m1 = (90 + ang1) / 2.0
        m2 = (ang1 + ang2) / 2.0
        m3 = (ang2 + ang3) / 2.0
        m4 = (ang3 - 270) / 2.0

        tikz_str = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "  \\draw[line width=1pt, fill=white] (0,0) -- (90:2.1) arc (90:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!12] (0,0) -- (%s:2.1) arc (%s:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!28] (0,0) -- (%s:2.1) arc (%s:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!45] (0,0) -- (%s:2.1) arc (%s:-270:2.1) -- cycle;\n"
            "  \\node at (%s:1.35) {$(2x+%s)\\%%$};\n"
            "  \\node at (%s:1.35) {$(3x-%s)\\%%$};\n"
            "  \\node at (%s:1.35) {$%s\\%%$};\n"
            "  \\node at (%s:1.35) {$x\\%%$};\n"
            "  \\fill (0,0) circle (1pt);\n"
            "  \\draw[line width=1pt, fill=white] (2.8,1.2) rectangle (3.15,1.44); \\node[right] at (3.22,1.32) {Nhóm $A$};\n"
            "  \\draw[line width=1pt, fill=black!12] (2.8,0.6) rectangle (3.15,0.84); \\node[right] at (3.22,0.72) {Nhóm $B$};\n"
            "  \\draw[line width=1pt, fill=black!28] (2.8,0.0) rectangle (3.15,0.24); \\node[right] at (3.22,0.12) {Nhóm $C$};\n"
            "  \\draw[line width=1pt, fill=black!45] (2.8,-0.6) rectangle (3.15,-0.36); \\node[right] at (3.22,-0.48) {Nhóm $D$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        ) % (
            round(ang1, 2), round(ang1, 2), round(ang1, 2), round(ang2, 2),
            round(ang2, 2), round(ang2, 2), round(ang3, 2),
            round(ang3, 2), round(ang3, 2),
            round(m1, 2), a0, round(m2, 2), b0, round(m3, 2), pC, round(m4, 2)
        )

        noidungcauhoi = (
            "Biểu đồ hình quạt tròn dưới đây biểu diễn tỉ lệ của bốn nhóm dữ liệu $A, B, C, D$ (với $x > 0$):\\\\*\n"
            "%s\n"
            "a) Tìm giá trị của $x$.\\\\*\n"
            "b) Tính tỉ lệ phần trăm cụ thể của từng nhóm và cho biết nhóm nào chiếm tỉ lệ lớn nhất."
            % (tikz_str)
        )

        loigiai = (
            "\\begin{enumEX}[a)]{1}\n"
            "\\item Vì cả hình tròn biểu diễn toàn bộ dữ liệu ứng với $100\\%%$ nên tổng tỉ lệ của bốn nhóm bằng $100\\%%$. Ta có:\\\\*\n"
            "$(2x + %s) + (3x - %s) + %s + x = 100$\\\\*\n"
            "$6x + %s = 100$\\\\*\n"
            "$6x = %s$\\\\*\n"
            "$x = %s$.\n"
            "\\item Thay $x = %s$ vào biểu thức tỉ lệ của từng nhóm, ta được:\\\\*\n"
            "- Tỉ lệ nhóm $A$ là: $2 \\cdot %s + %s = %s\\%%$.\\\\*\n"
            "- Tỉ lệ nhóm $B$ là: $3 \\cdot %s - %s = %s\\%%$.\\\\*\n"
            "- Tỉ lệ nhóm $C$ là: $%s\\%%$.\\\\*\n"
            "- Tỉ lệ nhóm $D$ là: $%s\\%%$.\\\\*\n"
            "So sánh các tỉ lệ trên, ta thấy nhóm $%s$ chiếm tỉ lệ lớn nhất với $%s\\%%$."
            "\\end{enumEX}"
            % (a0, b0, pC, a0 - b0 + pC, 6 * x_val, x_val,
               x_val, x_val, a0, pA, x_val, b0, pB, pC, pD, max_grp, max_val)
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
