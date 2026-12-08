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

def bt_dang16_p4_b2_c5_ds7(self):
    # Dạng 16 (Ứng dụng thực tế): Quản lý tài chính cá nhân / Ngân sách gia đình
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        inc_trieu = random.choice([20, 24, 25, 30])
        inc_vnd = inc_trieu * 1000000
        p_sh, p_gd, p_tk, p_dp = 45, 25, 20, 10
        add_gd_trieu = random.choice([1, 2])
        while add_gd_trieu * 100 >= inc_trieu * p_dp:
            add_gd_trieu = 1
        add_gd_vnd = add_gd_trieu * 1000000

        gd_old = inc_vnd * p_gd // 100
        dp_old = inc_vnd * p_dp // 100
        gd_new = gd_old + add_gd_vnd
        dp_new = dp_old - add_gd_vnd

        p_gd_new = fmt_vn(gd_new * 100 / inc_vnd)
        p_dp_new = fmt_vn(dp_new * 100 / inc_vnd)

        ang1 = 90 - p_sh * 3.6
        ang2 = ang1 - p_gd * 3.6
        ang3 = ang2 - p_tk * 3.6
        m1, m2, m3, m4 = (90+ang1)/2, (ang1+ang2)/2, (ang2+ang3)/2, (ang3-270)/2

        tikz_str = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "  \\draw[line width=1pt, fill=white] (0,0) -- (90:2.1) arc (90:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!12] (0,0) -- (%s:2.1) arc (%s:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!28] (0,0) -- (%s:2.1) arc (%s:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!45] (0,0) -- (%s:2.1) arc (%s:-270:2.1) -- cycle;\n"
            "  \\node at (%s:1.35) {$45\\%%$};\n"
            "  \\node at (%s:1.35) {$25\\%%$};\n"
            "  \\node at (%s:1.35) {$20\\%%$};\n"
            "  \\node at (%s:1.35) {$10\\%%$};\n"
            "  \\fill (0,0) circle (1pt);\n"
            "  \\draw[line width=1pt, fill=white] (2.8,1.2) rectangle (3.15,1.44); \\node[right] at (3.22,1.32) {Sinh hoạt};\n"
            "  \\draw[line width=1pt, fill=black!12] (2.8,0.6) rectangle (3.15,0.84); \\node[right] at (3.22,0.72) {Giáo dục};\n"
            "  \\draw[line width=1pt, fill=black!28] (2.8,0.0) rectangle (3.15,0.24); \\node[right] at (3.22,0.12) {Tiết kiệm};\n"
            "  \\draw[line width=1pt, fill=black!45] (2.8,-0.6) rectangle (3.15,-0.36); \\node[right] at (3.22,-0.48) {Dự phòng};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        ) % (round(ang1,2), round(ang1,2), round(ang1,2), round(ang2,2),
             round(ang2,2), round(ang2,2), round(ang3,2),
             round(ang3,2), round(ang3,2),
             round(m1,2), round(m2,2), round(m3,2), round(m4,2))

        noidungcauhoi = (
            "Một gia đình có tổng thu nhập hàng tháng là $%s$ đồng, được phân bổ chi tiêu theo biểu đồ hình quạt tròn dưới đây:\\\\*\n"
            "%s\n"
            "a) Tính số tiền ban đầu dành cho khoản Giáo dục và khoản Dự phòng mỗi tháng.\\\\*\n"
            "b) Tháng tới, tiền học phí tăng thêm $%s$ đồng trong khi tổng thu nhập không đổi và gia đình quyết định cắt giảm toàn bộ phần tăng này từ khoản Dự phòng. Tính tỉ lệ phần trăm mới của hai khoản Giáo dục và Dự phòng trên biểu đồ chi tiêu tháng tới."
            % (fmt_int_space(inc_vnd), tikz_str, fmt_int_space(add_gd_vnd))
        )

        loigiai = (
            "\\begin{enumEX}[a)]{1}\n"
            "\\item Số tiền ban đầu dành cho khoản Giáo dục là: $%s \\cdot 25\\%% = %s$ (đồng).\\\\*\n"
            "Số tiền ban đầu dành cho khoản Dự phòng là: $%s \\cdot 10\\%% = %s$ (đồng).\n"
            "\\item Trong tháng tới, số tiền dành cho khoản Giáo dục là: $%s + %s = %s$ (đồng).\\\\*\n"
            "Số tiền dành cho khoản Dự phòng còn lại là: $%s - %s = %s$ (đồng).\\\\*\n"
            "Vì tổng thu nhập không đổi bằng $%s$ đồng nên tỉ lệ phần trăm mới là:\\\\*\n"
            "- Khoản Giáo dục chiếm: $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.\\\\*\n"
            "- Khoản Dự phòng chiếm: $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$."
            "\\end{enumEX}"
            % (fmt_int_space(inc_vnd), fmt_int_space(gd_old),
               fmt_int_space(inc_vnd), fmt_int_space(dp_old),
               fmt_int_space(gd_old), fmt_int_space(add_gd_vnd), fmt_int_space(gd_new),
               fmt_int_space(dp_old), fmt_int_space(add_gd_vnd), fmt_int_space(dp_new),
               fmt_int_space(inc_vnd),
               fmt_int_space(gd_new), fmt_int_space(inc_vnd), p_gd_new,
               fmt_int_space(dp_new), fmt_int_space(inc_vnd), p_dp_new)
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
