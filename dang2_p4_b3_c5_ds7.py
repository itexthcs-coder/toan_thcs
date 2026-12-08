# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)
from sympy.abc import x, y, z, t
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings

def fmt_vn(val):
    if isinstance(val, Decimal):
        s = str(val)
    elif isinstance(val, float):
        s = ('%.6f' % val).rstrip('0').rstrip('.')
    else:
        s = str(val)
    return s.replace('.', ',')
def bt_dang2_p4_b3_c5_ds7(self):
    # Dạng 2: Tìm hai giá trị ẩn dựa vào tổng và tỉ số trên biểu đồ đoạn thẳng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        p = choice([10, 20, 25, 50])
        if p == 10:
            a = randint(12, 20) * 10
            b = int(a * 11 // 10)
        elif p == 20:
            a = randint(10, 18) * 10
            b = int(a * 12 // 10)
        elif p == 25:
            a = randint(12, 20) * 8
            b = int(a * 5 // 4)
        else:
            a = randint(10, 16) * 10
            b = int(a * 3 // 2)
        q1 = choice([100, 120, 150, 160])
        pct_q4 = choice([25, 50, 75, 100])
        q4 = int(q1 * (100 + pct_q4) // 100)
        tong = q1 + a + b + q4
        
        hs = Decimal(100 + p) / Decimal(100)
        hs_str = fmt_vn(hs)
        tong_hs = Decimal(1) + hs
        tong_hs_str = fmt_vn(tong_hs)
        
        bang = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|c|}\n'
            '\\hline\n'
            'Quý & Quý I & Quý II & Quý III & Quý IV \\\\ \\hline\n'
            'Sản lượng (đơn vị) & $%s$ & $a$ & $b$ & $%s$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (q1, q4)
        
        noidungcauhoi = (
            '''Bảng thống kê dưới đây ghi nhận sản lượng $P$ (đơn vị) của một phân xưởng trong $4$ quý đầu năm để vẽ biểu đồ đoạn thẳng:%s
Biết rằng tổng sản lượng cả năm là $%s$ đơn vị và sản lượng Quý III tăng $%s\\%%$ so với Quý II. Tìm $a, b$ và tính phần trăm tăng trưởng sản lượng từ Quý I đến Quý IV.'''
            % (bang, tong, p)
        )
        
        loigiai = (
            '''Tổng sản lượng của Quý II và Quý III là:\\\\*
$a + b = %s - (%s + %s) = %s$ (đơn vị).\\\\*
Vì sản lượng Quý III tăng $%s\\%%$ so với Quý II nên $b = a + %s\\%% \\cdot a = %sa$.\\\\*
Thay $b = %sa$ vào tổng $a + b = %s$, ta được:\\\\*
$a + %sa = %s \\Rightarrow %sa = %s \\Rightarrow a = %s : %s = %s$.\\\\*
Suy ra sản lượng Quý III là: $b = %s - %s = %s$.\\\\*
Phần trăm tăng trưởng sản lượng từ Quý I đến Quý IV là:\\\\*
$\\dfrac{%s - %s}{%s} \\cdot 100\\%% = \\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.'''
            % (
                tong, q1, q4, a + b,
                p, p, hs_str,
                hs_str, a + b,
                hs_str, a + b, tong_hs_str, a + b, a + b, tong_hs_str, a,
                a + b, a, b,
                q4, q1, q1, q4 - q1, q1, pct_q4
            )
        )
        content = (
            '\\begin{minipage}{\\textwidth}\n'
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
            '\\end{ex}\n\\end{minipage}\n\n'
        )
        return content
