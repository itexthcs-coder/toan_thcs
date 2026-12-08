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

def bt_dang10_p4_b2_c5_ds7(self):
    # Dạng 10: Tìm điều kiện của tham số x để một hình quạt nằm trong khoảng phần trăm cho trước
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a, b, c = random.choice([(30, 50, 70), (40, 60, 100), (45, 55, 80), (50, 70, 120)])
        S0 = a + b + c
        x_min = math.ceil(S0 / 4.0)
        x_max = math.floor(S0 / 3.0)
        int_list = [str(i) for i in range(x_min, x_max + 1)]
        int_str = ", ".join(int_list)

        tab_q = (
            "\\begin{center}\n"
            "\\begin{tabular}{|c|c|c|c|c|}\n"
            "\\hline\n"
            "\\textbf{Nhóm dữ liệu} & Nhóm $1$ & Nhóm $2$ & Nhóm $3$ & Nhóm $4$ \\\\ \\hline\n"
            "\\textbf{Giá trị} & $%s$ & $%s$ & $%s$ & $x$ \\\\ \\hline\n"
            "\\end{tabular}\n"
            "\\end{center}"
        ) % (a, b, c)

        tikz_str = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "  \\draw[line width=1pt, fill=white] (0,0) -- (90:2.0) arc (90:18:2.0) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!12] (0,0) -- (18:2.0) arc (18:-72:2.0) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!28] (0,0) -- (-72:2.0) arc (-72:-189:2.0) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!45] (0,0) -- (-189:2.0) arc (-189:-270:2.0) -- cycle;\n"
            "  \\node at (54:1.3) {Nhóm $1$};\n"
            "  \\node at (-27:1.3) {Nhóm $2$};\n"
            "  \\node at (-130:1.3) {Nhóm $3$};\n"
            "  \\node at (-230:1.3) {Nhóm $4$};\n"
            "  \\fill (0,0) circle (1pt);\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            "Cho bốn nhóm số liệu được thống kê trong bảng sau và biểu diễn trên biểu đồ hình quạt tròn:\\\\*\n"
            "%s\n"
            "%s\n"
            "a) Viết biểu thức biểu diễn tổng dữ liệu và tỉ lệ phần trăm của Nhóm $4$ theo $x$ ($x > 0$).\\\\*\n"
            "b) Tìm tất cả các giá trị nguyên của $x$ sao cho hình quạt biểu diễn Nhóm $4$ chiếm từ $20\\%%$ đến $25\\%%$ tổng dữ liệu."
            % (tab_q, tikz_str)
        )

        loigiai = (
            "\\begin{enumEX}[a)]{1}\n"
            "\\item Tổng giá trị của cả bốn nhóm dữ liệu là: $%s + %s + %s + x = %s + x$.\\\\*\n"
            "Tỉ lệ phần trăm của Nhóm $4$ so với tổng dữ liệu là: $\\dfrac{x}{%s + x} \\cdot 100\\%%$.\n"
            "\\item Để hình quạt biểu diễn Nhóm $4$ chiếm từ $20\\%%$ đến $25\\%%$ tổng dữ liệu thì:\\\\*\n"
            "$\\dfrac{20}{100} \\le \\dfrac{x}{%s + x} \\le \\dfrac{25}{100}$, hay $\\dfrac{1}{5} \\le \\dfrac{x}{%s + x} \\le \\dfrac{1}{4}$.\\\\*\n"
            "- Từ $\\dfrac{1}{5} \\le \\dfrac{x}{%s + x} \\Rightarrow %s + x \\le 5x \\Rightarrow 4x \\ge %s \\Rightarrow x \\ge %s$.\\\\*\n"
            "- Từ $\\dfrac{x}{%s + x} \\le \\dfrac{1}{4} \\Rightarrow 4x \\le %s + x \\Rightarrow 3x \\le %s \\Rightarrow x \\le %s$.\\\\*\n"
            "Vì $x$ là số nguyên nên $x \\in \\{%s\\}$."
            "\\end{enumEX}"
            % (a, b, c, S0, S0, S0, S0, S0, S0, S0, fmt_vn(S0/4), S0, S0, S0, fmt_vn(round(S0/3, 2)), int_str)
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
