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

def bt_dang13_p4_b2_c5_ds7(self):
    # Dạng 13: Phân tích tỉ lệ của tập con trong một hình quạt
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        N_tot = random.choice([800, 1000, 1200])
        pM = random.choice([45, 50, 60])
        pK = 100 - pM
        ratios = [(r1, r2) for r1 in range(2, 6) for r2 in range(r1+1, 8) if math.gcd(r1, r2) == 1 and (pM * 10) % (r1 + r2) == 0]
        r1, r2 = random.choice(ratios)
        nM = N_tot * pM // 100
        nM1 = nM * r1 // (r1 + r2)
        nM2 = nM * r2 // (r1 + r2)
        pM1 = fmt_vn(pM * r1 / (r1 + r2))
        pM2 = fmt_vn(pM * r2 / (r1 + r2))

        ang1 = 90 - pM * 3.6
        m1, m2 = (90+ang1)/2, (ang1-270)/2

        tikz_str = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "  \\draw[line width=1pt, fill=black!20] (0,0) -- (90:2.1) arc (90:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=white] (0,0) -- (%s:2.1) arc (%s:-270:2.1) -- cycle;\n"
            "  \\node at (%s:1.35) {$%s\\%%$};\n"
            "  \\node at (%s:1.35) {$%s\\%%$};\n"
            "  \\fill (0,0) circle (1pt);\n"
            "  \\draw[line width=1pt, fill=black!20] (2.8,0.6) rectangle (3.15,0.84); \\node[right] at (3.22,0.72) {Hình quạt $M$};\n"
            "  \\draw[line width=1pt, fill=white] (2.8,-0.2) rectangle (3.15,0.04); \\node[right] at (3.22,-0.08) {Các phần khác};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        ) % (round(ang1,2), round(ang1,2), round(ang1,2), round(m1,2), pM, round(m2,2), pK)

        noidungcauhoi = (
            "Trong biểu đồ hình quạt tròn biểu diễn $%s$ phần tử dưới đây, hình quạt $M$ chiếm $%s\\%%$:\\\\*\n"
            "%s\n"
            "Trong nội bộ hình quạt $M$, các phần tử lại được chia thành hai nhóm con $M_1$ và $M_2$ theo tỉ lệ $%s : %s$.\\\\*\n"
            "a) Tính số lượng phần tử của mỗi nhóm con $M_1$ và $M_2$.\\\\*\n"
            "b) Nếu tách riêng $M_1$ và $M_2$ thành hai hình quạt độc lập trên biểu đồ ban đầu thì chúng chiếm bao nhiêu phần trăm mỗi loại?"
            % (fmt_int_space(N_tot), pM, tikz_str, r1, r2)
        )

        loigiai = (
            "\\begin{enumEX}[a)]{1}\n"
            "\\item Số lượng phần tử của hình quạt $M$ là: $%s \\cdot %s\\%% = %s$ (phần tử).\\\\*\n"
            "Vì $M_1$ và $M_2$ có tỉ lệ $%s : %s$ nên tổng số phần bằng nhau là: $%s + %s = %s$ (phần).\\\\*\n"
            "- Số phần tử của $M_1$ là: $\\dfrac{%s}{%s} \\cdot %s = %s$ (phần tử).\\\\*\n"
            "- Số phần tử của $M_2$ là: $\\dfrac{%s}{%s} \\cdot %s = %s$ (phần tử).\n"
            "\\item Khi tách riêng trên biểu đồ ban đầu (tổng $%s$ phần tử), tỉ lệ phần trăm mỗi loại là:\\\\*\n"
            "- Nhóm $M_1$ chiếm: $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.\\\\*\n"
            "- Nhóm $M_2$ chiếm: $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$."
            "\\end{enumEX}"
            % (fmt_int_space(N_tot), pM, nM, r1, r2, r1, r2, r1+r2,
               r1, r1+r2, nM, nM1, r2, r1+r2, nM, nM2,
               fmt_int_space(N_tot), nM1, fmt_int_space(N_tot), pM1, nM2, fmt_int_space(N_tot), pM2)
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
