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

def bt_dang3_p4_b2_c5_ds7(self):
    # Dạng 3: Bài toán hiệu - tỉ số giữa hai hình quạt
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        pM = random.choice([30, 35, 40])
        pN = random.choice([20, 25])
        rem = 100 - pM - pN
        ratios = [(r1, r2) for r1 in range(2, 6) for r2 in range(r1+1, 8) if math.gcd(r1, r2) == 1 and rem % (r1 + r2) == 0]
        r1, r2 = random.choice(ratios)
        pP = rem * r1 // (r1 + r2)
        pQ = rem * r2 // (r1 + r2)

        ang1 = 90 - pM * 3.6
        ang2 = ang1 - pN * 3.6
        ang3 = ang2 - pP * 3.6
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
            "  \\node at (%s:1.35) {$?$};\n"
            "  \\node at (%s:1.35) {$?$};\n"
            "  \\fill (0,0) circle (1pt);\n"
            "  \\draw[line width=1pt, fill=white] (2.8,1.2) rectangle (3.15,1.44); \\node[right] at (3.22,1.32) {Phần $M$};\n"
            "  \\draw[line width=1pt, fill=black!12] (2.8,0.6) rectangle (3.15,0.84); \\node[right] at (3.22,0.72) {Phần $N$};\n"
            "  \\draw[line width=1pt, fill=black!28] (2.8,0.0) rectangle (3.15,0.24); \\node[right] at (3.22,0.12) {Phần $P$};\n"
            "  \\draw[line width=1pt, fill=black!45] (2.8,-0.6) rectangle (3.15,-0.36); \\node[right] at (3.22,-0.48) {Phần $Q$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        ) % (round(ang1,2), round(ang1,2), round(ang1,2), round(ang2,2),
             round(ang2,2), round(ang2,2), round(ang3,2),
             round(ang3,2), round(ang3,2),
             round(m1,2), pM, round(m2,2), pN, round(m3,2), round(m4,2))

        noidungcauhoi = (
            "Trong biểu đồ hình quạt tròn biểu diễn bốn phần dữ liệu $M, N, P, Q$ dưới đây, phần $M$ chiếm $%s\\%%$, phần $N$ chiếm $%s\\%%$, hai phần $P$ và $Q$ có tỉ số diện tích là $%s : %s$:\\\\*\n"
            "%s\n"
            "a) Tính tổng tỉ lệ phần trăm của hai phần $P$ và $Q$.\\\\*\n"
            "b) Tính tỉ lệ phần trăm của mỗi phần $P$ và $Q$."
            % (pM, pN, r1, r2, tikz_str)
        )

        loigiai = (
            "\\begin{enumEX}[a)]{1}\n"
            "\\item Vì cả hình tròn ứng với $100\\%%$ nên tổng tỉ lệ phần trăm của hai phần $P$ và $Q$ là:\\\\*\n"
            "$100\\%% - (%s\\%% + %s\\%%) = 100\\%% - %s\\%% = %s\\%%$.\n"
            "\\item Vì tỉ số diện tích của hai hình quạt $P$ và $Q$ là $%s : %s$ nên tỉ lệ phần trăm của $P$ và $Q$ cũng có tỉ số là $%s : %s$.\\\\*\n"
            "Tổng số phần bằng nhau là: $%s + %s = %s$ (phần).\\\\*\n"
            "- Tỉ lệ phần trăm của phần $P$ là: $\\dfrac{%s}{%s} \\cdot %s\\%% = %s\\%%$.\\\\*\n"
            "- Tỉ lệ phần trăm của phần $Q$ là: $\\dfrac{%s}{%s} \\cdot %s\\%% = %s\\%%$."
            "\\end{enumEX}"
            % (pM, pN, pM + pN, rem, r1, r2, r1, r2, r1, r2, r1 + r2, r1, r1 + r2, rem, pP, r2, r1 + r2, rem, pQ)
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
