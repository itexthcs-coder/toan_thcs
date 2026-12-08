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

def bt_dang19_p4_b2_c5_ds7(self):
    # Dạng 19 (Ứng dụng thực tế): Tổ chức sự kiện & Hậu cần trường học
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        n_sample = random.choice([120, 150])
        n_all = random.choice([450, 500, 600])
        p_nl, p_td, p_nc, p_st = 40, 32, 20, 8
        c_nl = n_all * p_nl // 100
        c_td = n_all * p_td // 100
        c_nc = n_all * p_nc // 100
        c_st = n_all * p_st // 100

        tot_nl = int(round(c_nl * 1.1))
        tot_td = int(round(c_td * 1.1))
        tot_nc = int(round(c_nc * 1.1))
        tot_st = int(round(c_st * 1.1))

        ang1 = 90 - p_nl * 3.6
        ang2 = ang1 - p_td * 3.6
        ang3 = ang2 - p_nc * 3.6
        m1, m2, m3, m4 = (90+ang1)/2, (ang1+ang2)/2, (ang2+ang3)/2, (ang3-270)/2

        tikz_str = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "  \\draw[line width=1pt, fill=white] (0,0) -- (90:2.1) arc (90:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!12] (0,0) -- (%s:2.1) arc (%s:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!28] (0,0) -- (%s:2.1) arc (%s:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!45] (0,0) -- (%s:2.1) arc (%s:-270:2.1) -- cycle;\n"
            "  \\node at (%s:1.35) {$40\\%%$};\n"
            "  \\node at (%s:1.35) {$32\\%%$};\n"
            "  \\node at (%s:1.35) {$20\\%%$};\n"
            "  \\draw[line width=0.8pt] (%s:1.9) -- (%s:2.35);\n"
            "  \\node at (%s:2.6) {$8\\%%$};\n"
            "  \\fill (0,0) circle (1pt);\n"
            "  \\draw[line width=1pt, fill=white] (2.9,1.2) rectangle (3.25,1.44); \\node[right] at (3.32,1.32) {Nước lọc};\n"
            "  \\draw[line width=1pt, fill=black!12] (2.9,0.6) rectangle (3.25,0.84); \\node[right] at (3.32,0.72) {Trà đào};\n"
            "  \\draw[line width=1pt, fill=black!28] (2.9,0.0) rectangle (3.25,0.24); \\node[right] at (3.32,0.12) {Nước cam};\n"
            "  \\draw[line width=1pt, fill=black!45] (2.9,-0.6) rectangle (3.25,-0.36); \\node[right] at (3.32,-0.48) {Sữa tươi};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        ) % (round(ang1,2), round(ang1,2), round(ang1,2), round(ang2,2),
             round(ang2,2), round(ang2,2), round(ang3,2),
             round(ang3,2), round(ang3,2),
             round(m1,2), round(m2,2), round(m3,2), round(m4,2), round(m4,2), round(m4,2))

        noidungcauhoi = (
            "Ban tổ chức hội trại khối $7$ khảo sát nhu cầu nước uống của $%s$ học sinh đại diện và thu được biểu đồ hình quạt tròn dưới đây:\\\\*\n"
            "%s\n"
            "a) Áp dụng tỉ lệ từ mẫu khảo sát trên, hãy ước lượng số học sinh chọn mỗi loại nước uống trong toàn bộ $%s$ học sinh tham gia hội trại (mỗi học sinh chọn $1$ loại).\\\\*\n"
            "b) Để đảm bảo không bị thiếu, ban tổ chức quyết định đặt dự phòng thêm $10\\%%$ cho mỗi loại nước uống. Tính số lượng chai (hoặc hộp) mỗi loại cần đặt."
            % (n_sample, tikz_str, n_all)
        )

        loigiai = (
            "\\begin{enumEX}[a)]{1}\n"
            "\\item Ước lượng số lượng mỗi loại nước uống cho $%s$ học sinh là:\\\\*\n"
            "- Nước lọc: $%s \\cdot 40\\%% = %s$ (chai).\\\\*\n"
            "- Trà đào: $%s \\cdot 32\\%% = %s$ (chai).\\\\*\n"
            "- Nước cam: $%s \\cdot 20\\%% = %s$ (chai).\\\\*\n"
            "- Sữa tươi: $%s \\cdot 8\\%% = %s$ (hộp).\n"
            "\\item Khi đặt dự phòng thêm $10\\%%$ (tức là bằng $110\\%%$ số lượng ước lượng), số lượng cần đặt mỗi loại là:\\\\*\n"
            "- Nước lọc: $%s \\cdot 110\\%% = %s$ (chai).\\\\*\n"
            "- Trà đào: $%s \\cdot 110\\%% = %s$ (chai).\\\\*\n"
            "- Nước cam: $%s \\cdot 110\\%% = %s$ (chai).\\\\*\n"
            "- Sữa tươi: $%s \\cdot 110\\%% = %s$ (hộp)."
            "\\end{enumEX}"
            % (n_all,
               n_all, c_nl, n_all, c_td, n_all, c_nc, n_all, c_st,
               c_nl, tot_nl, c_td, tot_td, c_nc, tot_nc, c_st, tot_st)
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
