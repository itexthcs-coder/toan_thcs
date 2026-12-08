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

def bt_dang9_p4_b2_c5_ds7(self):
    # Dạng 9: So sánh giá trị tuyệt đối từ hai biểu đồ khác tổng thể
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        cfg = random.choice([
            (500, 24, 320, 37.5),
            (600, 25, 400, 35),
            (450, 32, 360, 42.5),
            (800, 22, 500, 36)
        ])
        N1, p1, N2, p2 = cfg
        v1 = int(round(N1 * p1 / 100))
        v2 = int(round(N2 * p2 / 100))
        p1_s = fmt_vn(p1)
        p2_s = fmt_vn(p2)
        rem1_s = fmt_vn(100 - p1)
        rem2_s = fmt_vn(100 - p2)

        if v1 > v2:
            comp_txt = "Biểu đồ $1$ có số lượng phần tử nhóm $K$ lớn hơn Biểu đồ $2$ là: $%s - %s = %s$ (phần tử)." % (v1, v2, v1 - v2)
        elif v2 > v1:
            comp_txt = "Biểu đồ $2$ có số lượng phần tử nhóm $K$ lớn hơn Biểu đồ $1$ là: $%s - %s = %s$ (phần tử)." % (v2, v1, v2 - v1)
        else:
            comp_txt = "Số lượng phần tử nhóm $K$ ở hai biểu đồ bằng nhau (đều bằng $%s$ phần tử)." % v1

        u1 = 90 - p1*3.6
        v_ang = 90 - p2*3.6

        tikz_str = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "  \\begin{scope}[shift={(-2.5,0)}]\n"
            "    \\draw[line width=1pt, fill=black!25] (0,0) -- (90:1.7) arc (90:%s:1.7) -- cycle;\n"
            "    \\draw[line width=1pt, fill=white] (0,0) -- (%s:1.7) arc (%s:-270:1.7) -- cycle;\n"
            "    \\node at (%s:1.05) {$%s\\%%$};\n"
            "    \\node at (%s:1.05) {$%s\\%%$};\n"
            "    \\fill (0,0) circle (1pt);\n"
            "    \\node[below] at (0,-1.9) {Biểu đồ $1$ ($%s$ phần tử)};\n"
            "  \\end{scope}\n"
            "  \\begin{scope}[shift={(1.8,0)}]\n"
            "    \\draw[line width=1pt, fill=black!25] (0,0) -- (90:1.7) arc (90:%s:1.7) -- cycle;\n"
            "    \\draw[line width=1pt, fill=white] (0,0) -- (%s:1.7) arc (%s:-270:1.7) -- cycle;\n"
            "    \\node at (%s:1.05) {$%s\\%%$};\n"
            "    \\node at (%s:1.05) {$%s\\%%$};\n"
            "    \\fill (0,0) circle (1pt);\n"
            "    \\node[below] at (0,-1.9) {Biểu đồ $2$ ($%s$ phần tử)};\n"
            "  \\end{scope}\n"
            "  \\draw[line width=1pt, fill=black!25] (3.9,0.5) rectangle (4.25,0.74); \\node[right] at (4.32,0.62) {Nhóm $K$};\n"
            "  \\draw[line width=1pt, fill=white] (3.9,-0.2) rectangle (4.25,0.04); \\node[right] at (4.32,-0.08) {Nhóm khác};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        ) % (round(u1,2), round(u1,2), round(u1,2), round((90+u1)/2,2), p1_s, round((u1-270)/2,2), rem1_s, N1,
             round(v_ang,2), round(v_ang,2), round(v_ang,2), round((90+v_ang)/2,2), p2_s, round((v_ang-270)/2,2), rem2_s, N2)

        noidungcauhoi = (
            "Hai biểu đồ hình quạt tròn dưới đây biểu diễn tỉ lệ của nhóm $K$ trong hai tập dữ liệu có quy mô khác nhau:\\\\*\n"
            "%s\n"
            "a) Tính số phần tử thuộc nhóm $K$ trong mỗi biểu đồ.\\\\*\n"
            "b) Hỏi nhóm $K$ ở biểu đồ nào có số lượng phần tử thực tế lớn hơn và lớn hơn bao nhiêu phần tử?"
            % (tikz_str)
        )

        loigiai = (
            "\\begin{enumEX}[a)]{1}\n"
            "\\item Số phần tử thuộc nhóm $K$ ở Biểu đồ $1$ là: $%s \\cdot %s\\%% = %s$ (phần tử).\\\\*\n"
            "Số phần tử thuộc nhóm $K$ ở Biểu đồ $2$ là: $%s \\cdot %s\\%% = %s$ (phần tử).\n"
            "\\item %s"
            "\\end{enumEX}"
            % (N1, p1_s, v1, N2, p2_s, v2, comp_txt)
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
