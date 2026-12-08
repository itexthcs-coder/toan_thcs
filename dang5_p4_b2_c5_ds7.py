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

def bt_dang5_p4_b2_c5_ds7(self):
    # Dạng 5: Khôi phục bảng thống kê và biểu đồ bị khuyết thông tin
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        N_total = random.choice([200, 300, 400, 500])
        p1, p2, p3, p4 = random.choice([(25, 40, 20, 15), (20, 35, 30, 15), (30, 40, 15, 15), (15, 45, 25, 15)])
        n1 = N_total * p1 // 100
        n2 = N_total * p2 // 100
        n3 = N_total * p3 // 100
        n4 = N_total * p4 // 100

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
            "  \\node at (%s:1.35) {$?$};\n"
            "  \\node at (%s:1.35) {$%s\\%%$};\n"
            "  \\node at (%s:1.35) {$?$};\n"
            "  \\node at (%s:1.35) {$x\\%%$};\n"
            "  \\fill (0,0) circle (1pt);\n"
            "  \\draw[line width=1pt, fill=white] (2.8,1.2) rectangle (3.15,1.44); \\node[right] at (3.22,1.32) {Loại I};\n"
            "  \\draw[line width=1pt, fill=black!12] (2.8,0.6) rectangle (3.15,0.84); \\node[right] at (3.22,0.72) {Loại II};\n"
            "  \\draw[line width=1pt, fill=black!28] (2.8,0.0) rectangle (3.15,0.24); \\node[right] at (3.22,0.12) {Loại III};\n"
            "  \\draw[line width=1pt, fill=black!45] (2.8,-0.6) rectangle (3.15,-0.36); \\node[right] at (3.22,-0.48) {Loại IV};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        ) % (round(ang1,2), round(ang1,2), round(ang1,2), round(ang2,2),
             round(ang2,2), round(ang2,2), round(ang3,2),
             round(ang3,2), round(ang3,2),
             round(m1,2), round(m2,2), p2, round(m3,2), round(m4,2))

        tab_q = (
            "\\begin{center}\n"
            "\\begin{tabular}{|c|c|c|c|c|}\n"
            "\\hline\n"
            "\\textbf{Phân loại} & Loại I & Loại II & Loại III & Loại IV \\\\ \\hline\n"
            "\\textbf{Số lượng} & $%s$ & $?$ & $%s$ & $?$ \\\\ \\hline\n"
            "\\textbf{Tỉ lệ} & $?$ & $%s\\%%$ & $?$ & $x\\%%$ \\\\ \\hline\n"
            "\\end{tabular}\n"
            "\\end{center}"
        ) % (n1, n3, p2)

        tab_sol = (
            "\\begin{center}\n"
            "\\begin{tabular}{|c|c|c|c|c|}\n"
            "\\hline\n"
            "\\textbf{Phân loại} & Loại I & Loại II & Loại III & Loại IV \\\\ \\hline\n"
            "\\textbf{Số lượng} & $%s$ & $%s$ & $%s$ & $%s$ \\\\ \\hline\n"
            "\\textbf{Tỉ lệ} & $%s\\%%$ & $%s\\%%$ & $%s\\%%$ & $%s\\%%$ \\\\ \\hline\n"
            "\\end{tabular}\n"
            "\\end{center}"
        ) % (n1, n2, n3, n4, p1, p2, p3, p4)

        noidungcauhoi = (
            "Bảng thống kê và biểu đồ hình quạt tròn của một tập dữ liệu gồm $%s$ phần tử chia thành bốn loại bị mờ mất một số vị trí như sau:\\\\*\n"
            "%s\n"
            "%s\n"
            "a) Tìm các tỉ lệ phần trăm còn thiếu (bao gồm giá trị $x$) trên biểu đồ.\\\\*\n"
            "b) Hoàn thiện bảng thống kê đầy đủ cả số lượng và tỉ lệ phần trăm của bốn loại."
            % (N_total, tab_q, tikz_str)
        )

        loigiai = (
            "\\begin{enumEX}[a)]{1}\n"
            "\\item Tỉ lệ phần trăm của Loại I là: $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.\\\\*\n"
            "Tỉ lệ phần trăm của Loại III là: $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.\\\\*\n"
            "Vì tổng tỉ lệ của bốn loại bằng $100\\%%$ nên tỉ lệ của Loại IV là:\\\\*\n"
            "$x\\%% = 100\\%% - (%s\\%% + %s\\%% + %s\\%%) = %s\\%%$. Vậy $x = %s$.\n"
            "\\item Số lượng phần tử của Loại II là: $%s \\cdot %s\\%% = %s$ (phần tử).\\\\*\n"
            "Số lượng phần tử của Loại IV là: $%s \\cdot %s\\%% = %s$ (phần tử).\\\\*\n"
            "Ta có bảng thống kê hoàn chỉnh:\\\\*\n"
            "%s"
            "\\end{enumEX}"
            % (n1, N_total, p1, n3, N_total, p3, p1, p2, p3, p4, p4,
               N_total, p2, n2, N_total, p4, n4, tab_sol)
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
