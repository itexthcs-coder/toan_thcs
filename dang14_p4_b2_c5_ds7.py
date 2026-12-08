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

def bt_dang14_p4_b2_c5_ds7(self):
    # Dạng 14: Bài toán tỉ lệ nghịch trong phân chia hình quạt
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        cfg = random.choice([
            (2, 3, 4, 650),
            (2, 4, 5, 760),
            (3, 4, 6, 450),
            (2, 3, 6, 600)
        ])
        k1, k2, k3, N_tot = cfg
        lcm_k = math.lcm(k1, k2, k3)
        w1, w2, w3 = lcm_k // k1, lcm_k // k2, lcm_k // k3
        W = w1 + w2 + w3
        nA = N_tot * w1 // W
        nB = N_tot * w2 // W
        nC = N_tot * w3 // W

        pA_s = fmt_vn(Decimal(str(nA * 100)) / Decimal(str(N_tot)), 1)
        pB_s = fmt_vn(Decimal(str(nB * 100)) / Decimal(str(N_tot)), 1)
        pC_s = fmt_vn(Decimal(str(nC * 100)) / Decimal(str(N_tot)), 1)

        ang1 = 90 - (nA * 360.0 / N_tot)
        ang2 = ang1 - (nB * 360.0 / N_tot)
        m1, m2, m3 = (90+ang1)/2, (ang1+ang2)/2, (ang2-270)/2

        tikz_str = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "  \\draw[line width=1pt, fill=white] (0,0) -- (90:2.1) arc (90:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!15] (0,0) -- (%s:2.1) arc (%s:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!35] (0,0) -- (%s:2.1) arc (%s:-270:2.1) -- cycle;\n"
            "  \\node at (%s:1.35) {Nhóm $A$};\n"
            "  \\node at (%s:1.35) {Nhóm $B$};\n"
            "  \\node at (%s:1.35) {Nhóm $C$};\n"
            "  \\fill (0,0) circle (1pt);\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        ) % (round(ang1,2), round(ang1,2), round(ang1,2), round(ang2,2),
             round(ang2,2), round(ang2,2), round(m1,2), round(m2,2), round(m3,2))

        noidungcauhoi = (
            "Một tập dữ liệu gồm $%s$ đơn vị được chia thành ba nhóm $A, B, C$ để vẽ biểu đồ hình quạt tròn như hình vẽ:\\\\*\n"
            "%s\n"
            "Biết rằng tỉ lệ phần trăm của ba nhóm $A, B, C$ lần lượt tỉ lệ nghịch với $%s$, $%s$, $%s$.\\\\*\n"
            "a) Tính số lượng đơn vị của mỗi nhóm $A, B, C$.\\\\*\n"
            "b) Tính tỉ lệ phần trăm (làm tròn đến hàng phần mười nếu cần) của từng nhóm trên biểu đồ."
            % (N_tot, tikz_str, k1, k2, k3)
        )

        loigiai = (
            "\\begin{enumEX}[a)]{1}\n"
            "\\item Gọi số lượng đơn vị của ba nhóm $A, B, C$ lần lượt là $x, y, z$ ($x, y, z > 0$).\\\\*\n"
            "Vì tỉ lệ phần trăm (và số đơn vị) của $A, B, C$ tỉ lệ nghịch với $%s, %s, %s$ nên:\\\\*\n"
            "$%sx = %sy = %sz \\Rightarrow \\dfrac{x}{%s} = \\dfrac{y}{%s} = \\dfrac{z}{%s}$.\\\\*\n"
            "Áp dụng tính chất dãy tỉ số bằng nhau, ta có:\\\\*\n"
            "$\\dfrac{x}{%s} = \\dfrac{y}{%s} = \\dfrac{z}{%s} = \\dfrac{x + y + z}{%s + %s + %s} = \\dfrac{%s}{%s} = %s$.\\\\*\n"
            "Suy ra: $x = %s \\cdot %s = %s$; $y = %s \\cdot %s = %s$; $z = %s \\cdot %s = %s$.\n"
            "\\item Tỉ lệ phần trăm của từng nhóm trên biểu đồ là:\\\\*\n"
            "- Nhóm $A$: $\\dfrac{%s}{%s} \\cdot 100\\%% \\approx %s\\%%$.\\\\*\n"
            "- Nhóm $B$: $\\dfrac{%s}{%s} \\cdot 100\\%% \\approx %s\\%%$.\\\\*\n"
            "- Nhóm $C$: $\\dfrac{%s}{%s} \\cdot 100\\%% \\approx %s\\%%$."
            "\\end{enumEX}"
            % (k1, k2, k3, k1, k2, k3, w1, w2, w3,
               w1, w2, w3, w1, w2, w3, N_tot, W, N_tot // W,
               w1, N_tot // W, nA, w2, N_tot // W, nB, w3, N_tot // W, nC,
               nA, N_tot, pA_s, nB, N_tot, pB_s, nC, N_tot, pC_s)
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
