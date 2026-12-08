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

def bt_dang12_p4_b2_c5_ds7(self):
    # Dạng 12: Bài toán tìm tổng số phần tử dựa trên tính chia hết
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        configs = [
            ((12, 28, 36, 24), 25, 140, 170, 150),
            ((15, 35, 30, 20), 20, 170, 195, 180),
            ((16, 24, 32, 28), 25, 160, 190, 175),
            ((18, 27, 35, 20), 100, 180, 240, 200)
        ]
        (p1, p2, p3, p4), step_n, low_b, high_b, N_ans = random.choice(configs)
        n1 = N_ans * p1 // 100
        n2 = N_ans * p2 // 100
        n3 = N_ans * p3 // 100
        n4 = N_ans * p4 // 100

        ang1 = 90 - p1 * 3.6
        ang2 = ang1 - p2 * 3.6
        ang3 = ang2 - p3 * 3.6
        m1, m2, m3, m4 = (90+ang1)/2, (ang1+ang2)/2, (ang2+ang3)/2, (ang3-270)/2

        tikz_str = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "  \\draw[line width=1pt, fill=white] (0,0) -- (90:2.1) arc (90:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!12] (0,0) -- (%s:2.1) arc (%s:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!28] (0,0) -- (%s:2.1) arc (%s:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!45] (0,0) -- (%s:2.1) arc (%s:-270:2.1) -- cycle;\n"
            "  \\node at (%s:1.35) {$%s\\%%$};\n"
            "  \\node at (%s:1.35) {$%s\\%%$};\n"
            "  \\node at (%s:1.35) {$%s\\%%$};\n"
            "  \\node at (%s:1.35) {$%s\\%%$};\n"
            "  \\fill (0,0) circle (1pt);\n"
            "  \\draw[line width=1pt, fill=white] (2.8,1.2) rectangle (3.15,1.44); \\node[right] at (3.22,1.32) {Thành phần $1$};\n"
            "  \\draw[line width=1pt, fill=black!12] (2.8,0.6) rectangle (3.15,0.84); \\node[right] at (3.22,0.72) {Thành phần $2$};\n"
            "  \\draw[line width=1pt, fill=black!28] (2.8,0.0) rectangle (3.15,0.24); \\node[right] at (3.22,0.12) {Thành phần $3$};\n"
            "  \\draw[line width=1pt, fill=black!45] (2.8,-0.6) rectangle (3.15,-0.36); \\node[right] at (3.22,-0.48) {Thành phần $4$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        ) % (round(ang1,2), round(ang1,2), round(ang1,2), round(ang2,2),
             round(ang2,2), round(ang2,2), round(ang3,2),
             round(ang3,2), round(ang3,2),
             round(m1,2), p1, round(m2,2), p2, round(m3,2), p3, round(m4,2), p4)

        f1 = Fraction(p1, 100)
        f2 = Fraction(p2, 100)
        f3 = Fraction(p3, 100)
        f4 = Fraction(p4, 100)

        noidungcauhoi = (
            "Một biểu đồ hình quạt tròn gồm bốn thành phần có tỉ lệ phần trăm như hình vẽ:\\\\*\n"
            "%s\n"
            "Biết tổng số đối tượng khảo sát $N$ là một số tự nhiên nằm trong khoảng từ $%s$ đến $%s$ (và số lượng mỗi thành phần đều là số tự nhiên).\\\\*\n"
            "a) Tìm chính xác tổng số đối tượng khảo sát $N$.\\\\*\n"
            "b) Tính số lượng đối tượng của từng thành phần."
            % (tikz_str, low_b, high_b)
        )

        loigiai = (
            "\\begin{enumEX}[a)]{1}\n"
            "\\item Đổi các tỉ lệ phần trăm sang phân số tối giản:\\\\*\n"
            "$%s\\%% = \\dfrac{%s}{%s}$; $%s\\%% = \\dfrac{%s}{%s}$; $%s\\%% = \\dfrac{%s}{%s}$; $%s\\%% = \\dfrac{%s}{%s}$.\\\\*\n"
            "Vì số lượng của từng thành phần đều là số tự nhiên nên $N$ phải đồng thời chia hết cho các mẫu số trên, suy ra $N$ chia hết cho $%s$.\\\\*\n"
            "Mặt khác, $N$ là số tự nhiên nằm trong khoảng từ $%s$ đến $%s$ nên $N = %s$.\n"
            "\\item Số lượng đối tượng của từng thành phần là:\\\\*\n"
            "- Thành phần $1$: $%s \\cdot %s\\%% = %s$ (đối tượng).\\\\*\n"
            "- Thành phần $2$: $%s \\cdot %s\\%% = %s$ (đối tượng).\\\\*\n"
            "- Thành phần $3$: $%s \\cdot %s\\%% = %s$ (đối tượng).\\\\*\n"
            "- Thành phần $4$: $%s \\cdot %s\\%% = %s$ (đối tượng)."
            "\\end{enumEX}"
            % (p1, f1.numerator, f1.denominator, p2, f2.numerator, f2.denominator,
               p3, f3.numerator, f3.denominator, p4, f4.numerator, f4.denominator,
               step_n, low_b, high_b, N_ans,
               N_ans, p1, n1, N_ans, p2, n2, N_ans, p3, n3, N_ans, p4, n4)
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
