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

def bt_dang17_p4_b2_c5_ds7(self):
    # Dạng 17 (Ứng dụng thực tế): Kinh doanh & Chiến lược nhập hàng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        rev_qt = random.choice([60, 90, 120, 150])
        p_sm, p_qt, p_v, p_pk = 35, 30, 25, 10
        tot_q1 = rev_qt * 100 // p_qt
        rev_pk1 = tot_q1 * p_pk // 100
        inc_pct = random.choice([20, 25, 50])
        tot_q2 = tot_q1 * (100 + inc_pct) // 100
        rev_pk2 = rev_pk1 * 2
        p_pk2 = fmt_vn(Decimal(str(rev_pk2 * 100)) / Decimal(str(tot_q2)), 1)

        ang1 = 90 - p_sm * 3.6
        ang2 = ang1 - p_qt * 3.6
        ang3 = ang2 - p_v * 3.6
        m1, m2, m3, m4 = (90+ang1)/2, (ang1+ang2)/2, (ang2+ang3)/2, (ang3-270)/2

        tikz_str = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "  \\draw[line width=1pt, fill=white] (0,0) -- (90:2.1) arc (90:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!12] (0,0) -- (%s:2.1) arc (%s:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!28] (0,0) -- (%s:2.1) arc (%s:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!45] (0,0) -- (%s:2.1) arc (%s:-270:2.1) -- cycle;\n"
            "  \\node at (%s:1.35) {$35\\%%$};\n"
            "  \\node at (%s:1.35) {$30\\%%$};\n"
            "  \\node at (%s:1.35) {$25\\%%$};\n"
            "  \\node at (%s:1.35) {$10\\%%$};\n"
            "  \\fill (0,0) circle (1pt);\n"
            "  \\draw[line width=1pt, fill=white] (2.8,1.2) rectangle (3.15,1.44); \\node[right] at (3.22,1.32) {Áo sơ mi};\n"
            "  \\draw[line width=1pt, fill=black!12] (2.8,0.6) rectangle (3.15,0.84); \\node[right] at (3.22,0.72) {Quần tây};\n"
            "  \\draw[line width=1pt, fill=black!28] (2.8,0.0) rectangle (3.15,0.24); \\node[right] at (3.22,0.12) {Váy};\n"
            "  \\draw[line width=1pt, fill=black!45] (2.8,-0.6) rectangle (3.15,-0.36); \\node[right] at (3.22,-0.48) {Phụ kiện};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        ) % (round(ang1,2), round(ang1,2), round(ang1,2), round(ang2,2),
             round(ang2,2), round(ang2,2), round(ang3,2),
             round(ang3,2), round(ang3,2),
             round(m1,2), round(m2,2), round(m3,2), round(m4,2))

        noidungcauhoi = (
            "Một cửa hàng thời trang thống kê tỉ lệ doanh thu các mặt hàng trong quý I bằng biểu đồ hình quạt tròn như hình vẽ:\\\\*\n"
            "%s\n"
            "Biết doanh thu từ mặt hàng Quần tây trong quý I đạt $%s$ triệu đồng.\\\\*\n"
            "a) Tính tổng doanh thu của cửa hàng và doanh thu từ mặt hàng Phụ kiện trong quý I.\\\\*\n"
            "b) Sang quý II, cửa hàng đặt mục tiêu tăng tổng doanh thu thêm $%s\\%%$ và dự kiến doanh thu Phụ kiện tăng gấp đôi so với quý I. Hỏi khi đó Phụ kiện sẽ chiếm tỉ trọng bao nhiêu phần trăm (làm tròn đến hàng phần mười) trên biểu đồ doanh thu quý II?"
            % (tikz_str, rev_qt, inc_pct)
        )

        loigiai = (
            "\\begin{enumEX}[a)]{1}\n"
            "\\item Tổng doanh thu của cửa hàng trong quý I là: $%s : 30\\%% = %s$ (triệu đồng).\\\\*\n"
            "Doanh thu từ mặt hàng Phụ kiện trong quý I là: $%s \\cdot 10\\%% = %s$ (triệu đồng).\n"
            "\\item Mục tiêu tổng doanh thu quý II là: $%s \\cdot (100\\%% + %s\\%%) = %s$ (triệu đồng).\\\\*\n"
            "Doanh thu dự kiến của Phụ kiện trong quý II là: $%s \\cdot 2 = %s$ (triệu đồng).\\\\*\n"
            "Tỉ trọng của Phụ kiện trên biểu đồ doanh thu quý II là: $\\dfrac{%s}{%s} \\cdot 100\\%% \\approx %s\\%%$."
            "\\end{enumEX}"
            % (rev_qt, tot_q1, tot_q1, rev_pk1, tot_q1, inc_pct, tot_q2, rev_pk1, rev_pk2, rev_pk2, tot_q2, p_pk2)
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
