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
def bt_dang20_p4_b3_c5_ds7(self):
    # Dạng 20: Môi trường & Năng lượng – Đánh giá hiệu quả tiết kiệm điện năng của hộ gia đình
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        cu = [randint(36, 40) * 10, randint(43, 47) * 10, randint(48, 52) * 10, randint(44, 48) * 10]
        moi = [cu[0] - randint(10, 14) * 10, cu[1] - randint(12, 16) * 10, cu[2] - randint(14, 18) * 10, cu[3] - randint(13, 17) * 10]
        tong_cu = sum(cu)
        tong_moi = sum(moi)
        tiet_kiem = tong_cu - tong_moi
        gia_dien = choice([2400, 2500, 2600])
        tien_tk = tiet_kiem * gia_dien
        
        bang = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|c|}\n'
            '\\hline\n'
            'Tháng & Tháng $5$ & Tháng $6$ & Tháng $7$ & Tháng $8$ \\\\ \\hline\n'
            'Năm ngoái ($\\text{kWh}$) & $%s$ & $%s$ & $%s$ & $%s$ \\\\ \\hline\n'
            'Năm nay ($\\text{kWh}$) & $%s$ & $%s$ & $%s$ & $%s$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % tuple(cu + moi)
        
        y_min = min(moi) - 30
        y_max = max(cu) + 30
        span = y_max - y_min
        def sy(v):
            return '%.2f' % (0.4 + 3.2 * (v - y_min) / span)
        
        tikz_lg = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt, ->] (0,0) -- (5.8,0) node[below] {Tháng};\n'
            '\\draw[line width=1pt, ->] (0,0) -- (0,4.0) node[left] {Sản lượng ($\\text{kWh}$)};\n'
            '\\foreach \\x/\\th in {1/5, 2.2/6, 3.4/7, 4.6/8}{\n'
            '  \\draw[line width=1pt] (\\x,0.08) -- (\\x,-0.08) node[below] {Tháng $\\th$};\n'
            '}\n'
            '\\coordinate (A1) at (1,%s); \\coordinate (A2) at (2.2,%s);\n'
            '\\coordinate (A3) at (3.4,%s); \\coordinate (A4) at (4.6,%s);\n'
            '\\coordinate (B1) at (1,%s); \\coordinate (B2) at (2.2,%s);\n'
            '\\coordinate (B3) at (3.4,%s); \\coordinate (B4) at (4.6,%s);\n'
            '\\draw[line width=1pt] (A1)--(A2)--(A3)--(A4);\n'
            '\\draw[line width=1pt, dashed] (B1)--(B2)--(B3)--(B4);\n'
            '\\foreach \\p in {A1,A2,A3,A4,B1,B2,B3,B4}{ \\fill (\\p) circle (1pt); }\n'
            '\\node[above] at (A1) {$%s$}; \\node[above] at (A2) {$%s$};\n'
            '\\node[above] at (A3) {$%s$}; \\node[above] at (A4) {$%s$};\n'
            '\\node[below] at (B1) {$%s$}; \\node[below] at (B2) {$%s$};\n'
            '\\node[below] at (B3) {$%s$}; \\node[below] at (B4) {$%s$};\n'
            '\\draw[line width=1pt] (3.8,3.8) -- (4.4,3.8) node[right] {Năm ngoái};\n'
            '\\draw[line width=1pt, dashed] (3.8,3.4) -- (4.4,3.4) node[right] {Năm nay};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (
            sy(cu[0]), sy(cu[1]), sy(cu[2]), sy(cu[3]),
            sy(moi[0]), sy(moi[1]), sy(moi[2]), sy(moi[3]),
            cu[0], cu[1], cu[2], cu[3],
            moi[0], moi[1], moi[2], moi[3]
        )
        
        noidungcauhoi = (
            '''Sản lượng điện tiêu thụ từ lưới điện quốc gia (đơn vị: $\\text{kWh}$) của một hộ gia đình trong $4$ tháng mùa hè (Tháng $5, 6, 7, 8$) giữa năm ngoái và năm nay (sau khi lắp hệ thống điện mặt trời áp mái và thay bóng đèn LED) được thống kê như sau:%s
\\begin{enumEX}[a)]{1}
\\item Vẽ biểu đồ đoạn thẳng kép so sánh lượng điện tiêu thụ của gia đình trong $4$ tháng mùa hè của hai năm.
\\item Tính tổng số $\\text{kWh}$ điện gia đình đã tiết kiệm được trong $4$ tháng mùa hè năm nay và tính số tiền điện tiết kiệm được (biết đơn giá điện bình quân là $%s$ đồng/$\\text{kWh}$).
\\end{enumEX}'''
            % (bang, gia_dien)
        )
        
        loigiai = (
            '''\\begin{enumEX}[a)]{1}
\\item Biểu đồ đoạn thẳng kép so sánh lượng điện tiêu thụ của gia đình trong $4$ tháng mùa hè của hai năm:%s
\\item Tổng lượng điện tiêu thụ trong $4$ tháng mùa hè năm ngoái là:\\\\*
$%s + %s + %s + %s = %s\\text{ (kWh)}$.\\\\*
Tổng lượng điện tiêu thụ trong $4$ tháng mùa hè năm nay là:\\\\*
$%s + %s + %s + %s = %s\\text{ (kWh)}$.\\\\*
Tổng lượng điện năng gia đình đã tiết kiệm được trong $4$ tháng mùa hè năm nay là:\\\\*
$%s - %s = %s\\text{ (kWh)}$.\\\\*
Số tiền điện tiết kiệm được là:\\\\*
$%s \\cdot %s = %s$ (đồng).
\\end{enumEX}'''
            % (
                tikz_lg,
                cu[0], cu[1], cu[2], cu[3], tong_cu,
                moi[0], moi[1], moi[2], moi[3], tong_moi,
                tong_cu, tong_moi, tiet_kiem,
                tiet_kiem, gia_dien, tien_tk
            )
        )
        content = (
            '\\begin{minipage}{\\textwidth}\n'
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
            '\\end{ex}\n\\end{minipage}\n\n'
        )
        return content
