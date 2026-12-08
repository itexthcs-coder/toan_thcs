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

def bt_dang8_p4_b2_c5_ds7(self):
    # Dạng 8: Gộp hai biểu đồ hình quạt tròn thành một biểu đồ chung
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        cfg = random.choice([
            (120, 180, (25, 50, 25), (40, 30, 30)),
            (200, 300, (30, 45, 25), (20, 50, 30)),
            (150, 250, (20, 60, 20), (36, 44, 20)),
            (100, 300, (35, 45, 20), (25, 55, 20))
        ])
        N1, N2, (a1, b1, c1), (a2, b2, c2) = cfg
        nA1, nB1, nC1 = N1*a1//100, N1*b1//100, N1*c1//100
        nA2, nB2, nC2 = N2*a2//100, N2*b2//100, N2*c2//100
        N_tot = N1 + N2
        nA, nB, nC = nA1 + nA2, nB1 + nB2, nC1 + nC2
        pA = fmt_vn(nA * 100 / N_tot)
        pB = fmt_vn(nB * 100 / N_tot)
        pC = fmt_vn(nC * 100 / N_tot)

        u1 = 90 - a1*3.6
        u2 = u1 - b1*3.6
        v1 = 90 - a2*3.6
        v2 = v1 - b2*3.6

        tikz_str = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "  \\begin{scope}[shift={(-2.6,0)}]\n"
            "    \\draw[line width=1pt, fill=white] (0,0) -- (90:1.7) arc (90:%s:1.7) -- cycle;\n"
            "    \\draw[line width=1pt, fill=black!15] (0,0) -- (%s:1.7) arc (%s:%s:1.7) -- cycle;\n"
            "    \\draw[line width=1pt, fill=black!35] (0,0) -- (%s:1.7) arc (%s:-270:1.7) -- cycle;\n"
            "    \\node at (%s:1.05) {$%s\\%%$};\n"
            "    \\node at (%s:1.05) {$%s\\%%$};\n"
            "    \\node at (%s:1.05) {$%s\\%%$};\n"
            "    \\fill (0,0) circle (1pt);\n"
            "    \\node[below] at (0,-1.9) {Tập $1$ ($%s$ phần tử)};\n"
            "  \\end{scope}\n"
            "  \\begin{scope}[shift={(1.8,0)}]\n"
            "    \\draw[line width=1pt, fill=white] (0,0) -- (90:1.7) arc (90:%s:1.7) -- cycle;\n"
            "    \\draw[line width=1pt, fill=black!15] (0,0) -- (%s:1.7) arc (%s:%s:1.7) -- cycle;\n"
            "    \\draw[line width=1pt, fill=black!35] (0,0) -- (%s:1.7) arc (%s:-270:1.7) -- cycle;\n"
            "    \\node at (%s:1.05) {$%s\\%%$};\n"
            "    \\node at (%s:1.05) {$%s\\%%$};\n"
            "    \\node at (%s:1.05) {$%s\\%%$};\n"
            "    \\fill (0,0) circle (1pt);\n"
            "    \\node[below] at (0,-1.9) {Tập $2$ ($%s$ phần tử)};\n"
            "  \\end{scope}\n"
            "  \\draw[line width=1pt, fill=white] (4.0,0.8) rectangle (4.35,1.04); \\node[right] at (4.42,0.92) {Mức $A$};\n"
            "  \\draw[line width=1pt, fill=black!15] (4.0,0.1) rectangle (4.35,0.34); \\node[right] at (4.42,0.22) {Mức $B$};\n"
            "  \\draw[line width=1pt, fill=black!35] (4.0,-0.6) rectangle (4.35,-0.36); \\node[right] at (4.42,-0.48) {Mức $C$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        ) % (round(u1,2), round(u1,2), round(u1,2), round(u2,2), round(u2,2), round(u2,2),
             round((90+u1)/2,2), a1, round((u1+u2)/2,2), b1, round((u2-270)/2,2), c1, N1,
             round(v1,2), round(v1,2), round(v1,2), round(v2,2), round(v2,2), round(v2,2),
             round((90+v1)/2,2), a2, round((v1+v2)/2,2), b2, round((v2-270)/2,2), c2, N2)

        tab_sol = (
            "\\begin{center}\n"
            "\\begin{tabular}{|c|c|c|c|}\n"
            "\\hline\n"
            "\\textbf{Phân loại} & Mức $A$ & Mức $B$ & Mức $C$ \\\\ \\hline\n"
            "\\textbf{Số lượng gộp} & $%s$ & $%s$ & $%s$ \\\\ \\hline\n"
            "\\textbf{Tỉ lệ phần trăm} & $%s\\%%$ & $%s\\%%$ & $%s\\%%$ \\\\ \\hline\n"
            "\\end{tabular}\n"
            "\\end{center}"
        ) % (nA, nB, nC, pA, pB, pC)

        noidungcauhoi = (
            "Hai tập dữ liệu độc lập có tổng số phần tử lần lượt là $%s$ và $%s$, đều được phân loại theo ba mức $A, B, C$ với các biểu đồ hình quạt tròn như sau:\\\\*\n"
            "%s\n"
            "a) Tính tổng số phần tử thuộc mỗi mức $A, B, C$ khi gộp chung cả hai tập dữ liệu.\\\\*\n"
            "b) Lập bảng tỉ lệ phần trăm để vẽ biểu đồ hình quạt tròn biểu diễn dữ liệu gộp của cả hai tập."
            % (N1, N2, tikz_str)
        )

        loigiai = (
            "\\begin{enumEX}[a)]{1}\n"
            "\\item Số phần tử từng mức ở Tập $1$ là:\\\\*\n"
            "- Mức $A$: $%s \\cdot %s\\%% = %s$; Mức $B$: $%s \\cdot %s\\%% = %s$; Mức $C$: $%s \\cdot %s\\%% = %s$.\\\\*\n"
            "Số phần tử từng mức ở Tập $2$ là:\\\\*\n"
            "- Mức $A$: $%s \\cdot %s\\%% = %s$; Mức $B$: $%s \\cdot %s\\%% = %s$; Mức $C$: $%s \\cdot %s\\%% = %s$.\\\\*\n"
            "Khi gộp chung hai tập dữ liệu, tổng số phần tử là $%s + %s = %s$ (phần tử), trong đó:\\\\*\n"
            "- Mức $A$ có: $%s + %s = %s$ (phần tử).\\\\*\n"
            "- Mức $B$ có: $%s + %s = %s$ (phần tử).\\\\*\n"
            "- Mức $C$ có: $%s + %s = %s$ (phần tử).\n"
            "\\item Tỉ lệ phần trăm của từng mức trong dữ liệu gộp là:\\\\*\n"
            "- Mức $A$: $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.\\\\*\n"
            "- Mức $B$: $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.\\\\*\n"
            "- Mức $C$: $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.\\\\*\n"
            "Ta có bảng thống kê tỉ lệ phần trăm:\\\\*\n"
            "%s"
            "\\end{enumEX}"
            % (N1, a1, nA1, N1, b1, nB1, N1, c1, nC1,
               N2, a2, nA2, N2, b2, nB2, N2, c2, nC2,
               N1, N2, N_tot,
               nA1, nA2, nA, nB1, nB2, nB, nC1, nC2, nC,
               nA, N_tot, pA, nB, N_tot, pB, nC, N_tot, pC, tab_sol)
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
