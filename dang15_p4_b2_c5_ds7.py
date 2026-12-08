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

def bt_dang15_p4_b2_c5_ds7(self):
    # Dạng 15: Kiểm tra tính hợp lệ và hiệu chỉnh sai số làm tròn của biểu đồ
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            a = random.randint(11, 20)
            b = random.randint(15, 25)
            c = random.randint(18, 30)
            S = a + b + c
            pa_0 = int((Decimal(str(a*100))/Decimal(str(S))).quantize(Decimal('1'), rounding=ROUND_HALF_UP))
            pb_0 = int((Decimal(str(b*100))/Decimal(str(S))).quantize(Decimal('1'), rounding=ROUND_HALF_UP))
            pc_0 = int((Decimal(str(c*100))/Decimal(str(S))).quantize(Decimal('1'), rounding=ROUND_HALF_UP))
            pa_1 = (Decimal(str(a*100))/Decimal(str(S))).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
            pb_1 = (Decimal(str(b*100))/Decimal(str(S))).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
            pc_1 = (Decimal(str(c*100))/Decimal(str(S))).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
            if (pa_0 + pb_0 + pc_0 != 100) and (pa_1 + pb_1 + pc_1 == Decimal('100.0')):
                break

        sum_0 = pa_0 + pb_0 + pc_0
        pa_1s = fmt_vn(pa_1, 1)
        pb_1s = fmt_vn(pb_1, 1)
        pc_1s = fmt_vn(pc_1, 1)

        ang1 = 90 - float(pa_1) * 3.6
        ang2 = ang1 - float(pb_1) * 3.6
        m1, m2, m3 = (90+ang1)/2, (ang1+ang2)/2, (ang2-270)/2

        tikz_str = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "  \\draw[line width=1pt, fill=white] (0,0) -- (90:2.1) arc (90:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!15] (0,0) -- (%s:2.1) arc (%s:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!35] (0,0) -- (%s:2.1) arc (%s:-270:2.1) -- cycle;\n"
            "  \\node at (%s:1.35) {$%s\\%%$};\n"
            "  \\node at (%s:1.35) {$%s\\%%$};\n"
            "  \\node at (%s:1.35) {$%s\\%%$};\n"
            "  \\fill (0,0) circle (1pt);\n"
            "  \\draw[line width=1pt, fill=white] (2.8,0.9) rectangle (3.15,1.14); \\node[right] at (3.22,1.02) {Mục $1$};\n"
            "  \\draw[line width=1pt, fill=black!15] (2.8,0.2) rectangle (3.15,0.44); \\node[right] at (3.22,0.32) {Mục $2$};\n"
            "  \\draw[line width=1pt, fill=black!35] (2.8,-0.5) rectangle (3.15,-0.26); \\node[right] at (3.22,-0.38) {Mục $3$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        ) % (round(ang1,2), round(ang1,2), round(ang1,2), round(ang2,2),
             round(ang2,2), round(ang2,2), round(m1,2), pa_0, round(m2,2), pb_0, round(m3,2), pc_0)

        tab_q = (
            "\\begin{center}\n"
            "\\begin{tabular}{|c|c|c|c|}\n"
            "\\hline\n"
            "\\textbf{Danh mục} & Mục $1$ & Mục $2$ & Mục $3$ \\\\ \\hline\n"
            "\\textbf{Giá trị thô} & $%s$ & $%s$ & $%s$ \\\\ \\hline\n"
            "\\end{tabular}\n"
            "\\end{center}"
        ) % (a, b, c)

        noidungcauhoi = (
            "Từ bảng số liệu thô gồm ba mục dưới đây, một học sinh tính tỉ lệ phần trăm làm tròn đến hàng đơn vị rồi vẽ biểu đồ hình quạt tròn như hình bên:\\\\*\n"
            "%s\n"
            "%s\n"
            "a) Hãy chỉ ra điểm chưa hợp lí về mặt toán học trên biểu đồ của bạn học sinh đó.\\\\*\n"
            "b) Tính lại các tỉ lệ phần trăm làm tròn đến hàng phần mười để hoàn thiện biểu đồ chính xác hơn."
            % (tab_q, tikz_str)
        )

        loigiai = (
            "\\begin{enumEX}[a)]{1}\n"
            "\\item Trên biểu đồ hình quạt tròn, tổng tỉ lệ phần trăm của tất cả các thành phần phải bằng $100\\%%$.\\\\*\n"
            "Tuy nhiên, tổng các tỉ lệ trên biểu đồ của bạn học sinh là: $%s\\%% + %s\\%% + %s\\%% = %s\\%% \\neq 100\\%%$.\\\\*\n"
            "Nguyên nhân là do sai số khi làm tròn các số thập phân đến hàng đơn vị.\n"
            "\\item Tổng giá trị của ba mục là: $%s + %s + %s = %s$.\\\\*\n"
            "Tính lại tỉ lệ phần trăm và làm tròn đến hàng phần mười:\\\\*\n"
            "- Mục $1$: $\\dfrac{%s}{%s} \\cdot 100\\%% \\approx %s\\%%$.\\\\*\n"
            "- Mục $2$: $\\dfrac{%s}{%s} \\cdot 100\\%% \\approx %s\\%%$.\\\\*\n"
            "- Mục $3$: $\\dfrac{%s}{%s} \\cdot 100\\%% \\approx %s\\%%$.\\\\*\n"
            "Kiểm tra lại tổng: $%s\\%% + %s\\%% + %s\\%% = 100\\%%$."
            "\\end{enumEX}"
            % (pa_0, pb_0, pc_0, sum_0,
               a, b, c, S,
               a, S, pa_1s, b, S, pb_1s, c, S, pc_1s,
               pa_1s, pb_1s, pc_1s)
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
