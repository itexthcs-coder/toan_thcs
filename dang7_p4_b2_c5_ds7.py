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

def bt_dang7_p4_b2_c5_ds7(self):
    # Dạng 7: Bài toán biến động dữ liệu - Chuyển dịch giữa các nhóm để hai góc ở tâm bằng nhau
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        N_total = random.choice([200, 300, 400, 500])
        p1, p2, p3 = random.choice([(45, 35, 20), (50, 30, 20), (48, 32, 20), (42, 34, 24)])
        n1 = N_total * p1 // 100
        n2 = N_total * p2 // 100
        n3 = N_total * p3 // 100
        n_target = (n1 + n3) // 2
        move_val = n1 - n_target
        p_target = fmt_vn((p1 + p3) / 2)

        ang1 = 90 - p1 * 3.6
        ang2 = ang1 - p2 * 3.6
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
            "  \\draw[line width=1pt, fill=white] (2.8,0.9) rectangle (3.15,1.14); \\node[right] at (3.22,1.02) {Phần $1$};\n"
            "  \\draw[line width=1pt, fill=black!15] (2.8,0.2) rectangle (3.15,0.44); \\node[right] at (3.22,0.32) {Phần $2$};\n"
            "  \\draw[line width=1pt, fill=black!35] (2.8,-0.5) rectangle (3.15,-0.26); \\node[right] at (3.22,-0.38) {Phần $3$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        ) % (round(ang1,2), round(ang1,2), round(ang1,2), round(ang2,2),
             round(ang2,2), round(ang2,2), round(m1,2), p1, round(m2,2), p2, round(m3,2), p3)

        noidungcauhoi = (
            "Một tập dữ liệu gồm $%s$ đơn vị được chia thành ba phần biểu diễn trên biểu đồ hình quạt tròn như hình vẽ:\\\\*\n"
            "%s\n"
            "a) Tính số đơn vị ban đầu của Phần $1$ và Phần $3$.\\\\*\n"
            "b) Hỏi phải chuyển bao nhiêu đơn vị từ Phần $1$ sang Phần $3$ để trên biểu đồ mới, góc ở tâm của hình quạt Phần $1$ và Phần $3$ bằng nhau?"
            % (N_total, tikz_str)
        )

        loigiai = (
            "\\begin{enumEX}[a)]{1}\n"
            "\\item Số đơn vị ban đầu của Phần $1$ là: $%s \\cdot %s\\%% = %s$ (đơn vị).\\\\*\n"
            "Số đơn vị ban đầu của Phần $3$ là: $%s \\cdot %s\\%% = %s$ (đơn vị).\n"
            "\\item Để trên biểu đồ mới, góc ở tâm của Phần $1$ và Phần $3$ bằng nhau thì tỉ lệ phần trăm (và số đơn vị) của hai phần này phải bằng nhau.\\\\*\n"
            "Khi chuyển đơn vị từ Phần $1$ sang Phần $3$, tổng số đơn vị của hai phần không đổi và bằng:\\\\*\n"
            "$%s + %s = %s$ (đơn vị).\\\\*\n"
            "Do đó, sau khi chuyển, mỗi phần có số đơn vị là: $\\dfrac{%s}{2} = %s$ (đơn vị) (ứng với tỉ lệ $%s\\%%$).\\\\*\n"
            "Vậy số đơn vị phải chuyển từ Phần $1$ sang Phần $3$ là: $%s - %s = %s$ (đơn vị)."
            "\\end{enumEX}"
            % (N_total, p1, n1, N_total, p3, n3, n1, n3, n1+n3, n1+n3, n_target, p_target, n1, n_target, move_val)
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
