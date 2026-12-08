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

def bt_dang11_p4_b2_c5_ds7(self):
    # Dạng 11: Tính tỉ lệ phần trăm khi biết phân số của diện tích và dùng Decimal làm tròn
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        cfg = random.choice([
            (1, 5, 3, 8),
            (1, 6, 1, 4),
            (1, 7, 2, 7),
            (1, 6, 2, 9),
            (1, 8, 1, 3)
        ])
        a1, a2, b1, b2 = cfg
        fA = Fraction(a1, a2)
        fB = Fraction(b1, b2)
        fC = (fA + fB) / 2
        fD = 1 - (fA + fB + fC)

        pA_exact = float(fA * 100)
        pB_exact = float(fB * 100)
        pC_exact = float(fC * 100)

        pA_str = fmt_vn(Decimal(str(fA.numerator * 100)) / Decimal(str(fA.denominator)), 1)
        pB_str = fmt_vn(Decimal(str(fB.numerator * 100)) / Decimal(str(fB.denominator)), 1)
        pC_str = fmt_vn(Decimal(str(fC.numerator * 100)) / Decimal(str(fC.denominator)), 1)
        pD_str = fmt_vn(Decimal(str(fD.numerator * 100)) / Decimal(str(fD.denominator)), 1)

        ang1 = 90 - pA_exact * 3.6
        ang2 = ang1 - pB_exact * 3.6
        ang3 = ang2 - pC_exact * 3.6
        m1, m2, m3, m4 = (90+ang1)/2, (ang1+ang2)/2, (ang2+ang3)/2, (ang3-270)/2

        tikz_str = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "  \\draw[line width=1pt, fill=white] (0,0) -- (90:2.1) arc (90:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!12] (0,0) -- (%s:2.1) arc (%s:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!28] (0,0) -- (%s:2.1) arc (%s:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!45] (0,0) -- (%s:2.1) arc (%s:-270:2.1) -- cycle;\n"
            "  \\node at (%s:1.35) {$A$};\n"
            "  \\node at (%s:1.35) {$B$};\n"
            "  \\node at (%s:1.35) {$C$};\n"
            "  \\node at (%s:1.35) {$D$};\n"
            "  \\fill (0,0) circle (1pt);\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        ) % (round(ang1,2), round(ang1,2), round(ang1,2), round(ang2,2),
             round(ang2,2), round(ang2,2), round(ang3,2),
             round(ang3,2), round(ang3,2),
             round(m1,2), round(m2,2), round(m3,2), round(m4,2))

        noidungcauhoi = (
            "Trên một biểu đồ hình quạt tròn gồm bốn hình quạt $A, B, C, D$ như hình vẽ, hình quạt $A$ chiếm $\\dfrac{%s}{%s}$ hình tròn, hình quạt $B$ chiếm $\\dfrac{%s}{%s}$ hình tròn, hình quạt $C$ có diện tích bằng trung bình cộng của hai hình quạt $A$ và $B$, phần còn lại là hình quạt $D$:\\\\*\n"
            "%s\n"
            "a) Tìm phân số biểu diễn phần diện tích của hình quạt $C$ và hình quạt $D$ so với cả hình tròn.\\\\*\n"
            "b) Tính tỉ lệ phần trăm (làm tròn kết quả đến hàng phần mười) của mỗi hình quạt $A, B, C, D$."
            % (a1, a2, b1, b2, tikz_str)
        )

        loigiai = (
            "\\begin{enumEX}[a)]{1}\n"
            "\\item Phân số biểu diễn diện tích hình quạt $C$ so với cả hình tròn là:\\\\*\n"
            "$\\left(\\dfrac{%s}{%s} + \\dfrac{%s}{%s}\\right) : 2 = \\dfrac{%s}{%s}$ (hình tròn).\\\\*\n"
            "Phân số biểu diễn diện tích hình quạt $D$ so với cả hình tròn là:\\\\*\n"
            "$1 - \\left(\\dfrac{%s}{%s} + \\dfrac{%s}{%s} + \\dfrac{%s}{%s}\\right) = \\dfrac{%s}{%s}$ (hình tròn).\n"
            "\\item Quy đổi sang tỉ lệ phần trăm (làm tròn đến hàng phần mười), ta được:\\\\*\n"
            "- Hình quạt $A$: $\\dfrac{%s}{%s} \\cdot 100\\%% \\approx %s\\%%$.\\\\*\n"
            "- Hình quạt $B$: $\\dfrac{%s}{%s} \\cdot 100\\%% \\approx %s\\%%$.\\\\*\n"
            "- Hình quạt $C$: $\\dfrac{%s}{%s} \\cdot 100\\%% \\approx %s\\%%$.\\\\*\n"
            "- Hình quạt $D$: $\\dfrac{%s}{%s} \\cdot 100\\%% \\approx %s\\%%$."
            "\\end{enumEX}"
            % (a1, a2, b1, b2, fC.numerator, fC.denominator,
               a1, a2, b1, b2, fC.numerator, fC.denominator, fD.numerator, fD.denominator,
               a1, a2, pA_str, b1, b2, pB_str, fC.numerator, fC.denominator, pC_str, fD.numerator, fD.denominator, pD_str)
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
