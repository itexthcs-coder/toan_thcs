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

def bt_dang20_p4_b2_c5_ds7(self):
    # Dạng 20 (Ứng dụng thực tế): Phân tích phản biện truyền thông & Báo chí
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        cfg = random.choice([
            (38, 29, 21, 12, 3, 1200000),
            (35, 30, 22, 13, 3, 1000000),
            (42, 26, 17, 15, 3, 1500000),
            (34, 31, 23, 12, 3, 800000)
        ])
        pA, pB, pC, pK, mult_claim, pop_tot = cfg
        nA = pop_tot * pA // 100
        nK = pop_tot * pK // 100
        diff_n = nA - nK
        ratio_exact = fmt_vn(Decimal(str(pA)) / Decimal(str(pK)), 2)

        ang1 = 90 - pA * 3.6
        ang2 = ang1 - pB * 3.6
        ang3 = ang2 - pC * 3.6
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
            "  \\draw[line width=1pt, fill=white] (2.9,1.2) rectangle (3.25,1.44); \\node[right] at (3.32,1.32) {Hãng $A$};\n"
            "  \\draw[line width=1pt, fill=black!12] (2.9,0.6) rectangle (3.25,0.84); \\node[right] at (3.32,0.72) {Hãng $B$};\n"
            "  \\draw[line width=1pt, fill=black!28] (2.9,0.0) rectangle (3.25,0.24); \\node[right] at (3.32,0.12) {Hãng $C$};\n"
            "  \\draw[line width=1pt, fill=black!45] (2.9,-0.6) rectangle (3.25,-0.36); \\node[right] at (3.32,-0.48) {Các hãng khác};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        ) % (round(ang1,2), round(ang1,2), round(ang1,2), round(ang2,2),
             round(ang2,2), round(ang2,2), round(ang3,2),
             round(ang3,2), round(ang3,2),
             round(m1,2), pA, round(m2,2), pB, round(m3,2), pC, round(m4,2), pK)

        noidungcauhoi = (
            "Một bài báo đăng biểu đồ hình quạt tròn về thị phần các hãng điện thoại tại thành phố $X$ như hình vẽ:\\\\*\n"
            "%s\n"
            "Kèm theo biểu đồ, bài báo kết luận: \\emph{``Số người dùng điện thoại hãng $A$ tại thành phố $X$ nhiều gấp hơn $%s$ lần tổng số người dùng của nhóm các hãng khác''}.\\\\*\n"
            "a) Dựa vào biểu đồ, hãy giải thích kết luận của bài báo là đúng hay sai.\\\\*\n"
            "b) Biết thành phố $X$ có khoảng $%s$ người dùng điện thoại, hãy ước tính độ chênh lệch giữa số người dùng hãng $A$ và nhóm các hãng khác."
            % (tikz_str, mult_claim, fmt_int_space(pop_tot))
        )

        loigiai = (
            "\\begin{enumEX}[a)]{1}\n"
            "\\item Trên biểu đồ, thị phần của hãng $A$ là $%s\\%%$, còn thị phần của nhóm các hãng khác là $%s\\%%$.\\\\*\n"
            "Tỉ số giữa số người dùng hãng $A$ và nhóm các hãng khác là: $\\dfrac{%s\\%%}{%s\\%%} = \\dfrac{%s}{%s} \\approx %s > %s$.\\\\*\n"
            "Vậy kết luận của bài báo là đúng.\n"
            "\\item Ước tính số người dùng điện thoại hãng $A$ là: $%s \\cdot %s\\%% = %s$ (người).\\\\*\n"
            "Ước tính số người dùng nhóm các hãng khác là: $%s \\cdot %s\\%% = %s$ (người).\\\\*\n"
            "Độ chênh lệch giữa hai nhóm là: $%s - %s = %s$ (người)."
            "\\end{enumEX}"
            % (pA, pK, pA, pK, pA, pK, ratio_exact, mult_claim,
               fmt_int_space(pop_tot), pA, fmt_int_space(nA),
               fmt_int_space(pop_tot), pK, fmt_int_space(nK),
               fmt_int_space(nA), fmt_int_space(nK), fmt_int_space(diff_n))
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
