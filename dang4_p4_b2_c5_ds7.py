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

def bt_dang4_p4_b2_c5_ds7(self):
    # Dạng 4: Quy đổi giữa tỉ lệ phần trăm và số đo góc ở tâm
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        p1 = random.choice([20, 25, 30, 40])
        ang1_deg = int(p1 * 3.6)
        rem_pct = 100 - p1
        ratios = [(r1, r2) for r1 in range(1, 5) for r2 in range(r1+1, 7) if math.gcd(r1, r2) == 1 and rem_pct % (r1 + r2) == 0]
        r1, r2 = random.choice(ratios)
        p2 = rem_pct * r1 // (r1 + r2)
        p3 = rem_pct * r2 // (r1 + r2)
        ang2_deg = int(round(p2 * 3.6))

        ang1 = 90 - ang1_deg
        ang2 = ang1 - ang2_deg
        m1, m2, m3 = (90+ang1)/2, (ang1+ang2)/2, (ang2-270)/2

        tikz_str = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "  \\draw[line width=1pt, fill=white] (0,0) -- (90:2.1) arc (90:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!15] (0,0) -- (%s:2.1) arc (%s:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!35] (0,0) -- (%s:2.1) arc (%s:-270:2.1) -- cycle;\n"
            "  \\node at (%s:1.35) {$a\\%%$};\n"
            "  \\node at (%s:1.35) {$b\\%%$};\n"
            "  \\node at (%s:1.35) {$c\\%%$};\n"
            "  \\fill (0,0) circle (1pt);\n"
            "  \\draw[line width=1pt, fill=white] (2.8,0.9) rectangle (3.15,1.14); \\node[right] at (3.22,1.02) {Hình quạt $1$};\n"
            "  \\draw[line width=1pt, fill=black!15] (2.8,0.2) rectangle (3.15,0.44); \\node[right] at (3.22,0.32) {Hình quạt $2$};\n"
            "  \\draw[line width=1pt, fill=black!35] (2.8,-0.5) rectangle (3.15,-0.26); \\node[right] at (3.22,-0.38) {Hình quạt $3$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        ) % (ang1, ang1, ang1, ang2, ang2, ang2, round(m1,2), round(m2,2), round(m3,2))

        noidungcauhoi = (
            "Một biểu đồ hình quạt tròn gồm ba hình quạt ứng với các tỉ lệ $a\\%%$, $b\\%%$, $c\\%%$ như hình vẽ:\\\\*\n"
            "%s\n"
            "Biết góc ở tâm của hình quạt thứ nhất bằng $%s^\\circ$, tỉ số giữa góc ở tâm của hình quạt thứ hai và hình quạt thứ ba là $%s : %s$.\\\\*\n"
            "a) Tính tỉ lệ phần trăm $a\\%%$ của hình quạt thứ nhất.\\\\*\n"
            "b) Tính tỉ lệ phần trăm $b\\%%$ và $c\\%%$ của hai hình quạt còn lại."
            % (tikz_str, ang1_deg, r1, r2)
        )

        loigiai = (
            "\\begin{enumEX}[a)]{1}\n"
            "\\item Vì cả hình tròn có góc ở tâm bằng $360^\\circ$ ứng với $100\\%%$ nên tỉ lệ phần trăm của hình quạt thứ nhất là:\\\\*\n"
            "$a\\%% = \\dfrac{%s^\\circ}{360^\\circ} \\cdot 100\\%% = %s\\%%$. Vậy $a = %s$.\n"
            "\\item Tổng tỉ lệ phần trăm của hai hình quạt còn lại là: $100\\%% - %s\\%% = %s\\%%$.\\\\*\n"
            "Vì góc ở tâm của hai hình quạt tỉ lệ thuận với tỉ lệ phần trăm của chúng nên $b : c = %s : %s$.\\\\*\n"
            "Tổng số phần bằng nhau là: $%s + %s = %s$ (phần).\\\\*\n"
            "Suy ra: $b\\%% = \\dfrac{%s}{%s} \\cdot %s\\%% = %s\\%%$ và $c\\%% = \\dfrac{%s}{%s} \\cdot %s\\%% = %s\\%%$.\\\\*\n"
            "Vậy $b = %s$ và $c = %s$."
            "\\end{enumEX}"
            % (ang1_deg, p1, p1, p1, rem_pct, r1, r2, r1, r2, r1+r2, r1, r1+r2, rem_pct, p2, r2, r1+r2, rem_pct, p3, p2, p3)
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
