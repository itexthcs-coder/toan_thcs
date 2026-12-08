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

def bt_dang6_p4_b2_c5_ds7(self):
    # Dạng 6: Bài toán biến động dữ liệu - Thêm phần tử vào một nhóm
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        cfg = random.choice([
            (200, 50, 30, 20, 50),
            (300, 50, 30, 20, 100),
            (150, 40, 40, 20, 50),
            (400, 45, 35, 20, 100)
        ])
        N0, pX, pY, pZ, add_Z = cfg
        nX = N0 * pX // 100
        nY = N0 * pY // 100
        nZ0 = N0 * pZ // 100
        nZ1 = nZ0 + add_Z
        N1 = N0 + add_Z

        npX = nX * 100 // N1
        npY = nY * 100 // N1
        npZ = nZ1 * 100 // N1

        ang1 = 90 - pX * 3.6
        ang2 = ang1 - pY * 3.6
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
            "  \\draw[line width=1pt, fill=white] (2.8,0.9) rectangle (3.15,1.14); \\node[right] at (3.22,1.02) {Nhóm $X$};\n"
            "  \\draw[line width=1pt, fill=black!15] (2.8,0.2) rectangle (3.15,0.44); \\node[right] at (3.22,0.32) {Nhóm $Y$};\n"
            "  \\draw[line width=1pt, fill=black!35] (2.8,-0.5) rectangle (3.15,-0.26); \\node[right] at (3.22,-0.38) {Nhóm $Z$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        ) % (round(ang1,2), round(ang1,2), round(ang1,2), round(ang2,2),
             round(ang2,2), round(ang2,2), round(m1,2), pX, round(m2,2), pY, round(m3,2), pZ)

        noidungcauhoi = (
            "Một biểu đồ hình quạt tròn ban đầu biểu diễn $%s$ phần tử gồm ba nhóm $X, Y, Z$ như hình vẽ:\\\\*\n"
            "%s\n"
            "a) Tính số phần tử ban đầu của mỗi nhóm $X, Y, Z$.\\\\*\n"
            "b) Nếu bổ sung thêm $%s$ phần tử vào nhóm $Z$ (giữ nguyên số lượng hai nhóm còn lại), hãy tính tỉ lệ phần trăm mới của mỗi nhóm trên biểu đồ hình quạt tròn."
            % (N0, tikz_str, add_Z)
        )

        loigiai = (
            "\\begin{enumEX}[a)]{1}\n"
            "\\item Số phần tử ban đầu của từng nhóm là:\\\\*\n"
            "- Nhóm $X$: $%s \\cdot %s\\%% = %s$ (phần tử).\\\\*\n"
            "- Nhóm $Y$: $%s \\cdot %s\\%% = %s$ (phần tử).\\\\*\n"
            "- Nhóm $Z$: $%s \\cdot %s\\%% = %s$ (phần tử).\n"
            "\\item Sau khi bổ sung thêm $%s$ phần tử vào nhóm $Z$, ta có:\\\\*\n"
            "- Số phần tử của nhóm $Z$ là: $%s + %s = %s$ (phần tử).\\\\*\n"
            "- Tổng số phần tử mới là: $%s + %s = %s$ (phần tử).\\\\*\n"
            "Tỉ lệ phần trăm mới của các nhóm là:\\\\*\n"
            "- Nhóm $X$: $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.\\\\*\n"
            "- Nhóm $Y$: $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.\\\\*\n"
            "- Nhóm $Z$: $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$."
            "\\end{enumEX}"
            % (N0, pX, nX, N0, pY, nY, N0, pZ, nZ0,
               add_Z, nZ0, add_Z, nZ1, N0, add_Z, N1,
               nX, N1, npX, nY, N1, npY, nZ1, N1, npZ)
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
