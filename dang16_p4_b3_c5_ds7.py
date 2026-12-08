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
def bt_dang16_p4_b3_c5_ds7(self):
    # Dạng 16: Quản trị tài chính cá nhân & Cân đối thu – chi gia đình
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        thu = [randint(21, 24), randint(24, 27), randint(19, 22), randint(20, 23), randint(23, 26), randint(22, 25)]
        chi = [thu[0] - randint(3, 5), thu[1] + randint(1, 3), thu[2] - randint(2, 4), thu[3] - randint(3, 5), thu[4] - randint(4, 6), thu[5] - randint(3, 5)]
        boi_chi = chi[1] - thu[1]
        tong_thu = sum(thu)
        tong_chi = sum(chi)
        tich_luy = tong_thu - tong_chi
        
        bang = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|c|c|c|}\n'
            '\\hline\n'
            'Tháng & Tháng $1$ & Tháng $2$ & Tháng $3$ & Tháng $4$ & Tháng $5$ & Tháng $6$ \\\\ \\hline\n'
            'Thu nhập (triệu đồng) & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\ \\hline\n'
            'Chi tiêu (triệu đồng) & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % tuple(thu + chi)
        
        y_min = min(chi) - 2
        y_max = max(chi[1], max(thu)) + 2
        span = y_max - y_min
        def sy(v):
            return '%.2f' % (0.4 + 3.2 * (v - y_min) / span)
        
        tikz_lg = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt, ->] (0,0) -- (6.8,0) node[below] {Tháng};\n'
            '\\draw[line width=1pt, ->] (0,0) -- (0,4.0) node[left] {Triệu đồng};\n'
            '\\foreach \\x in {1,2,3,4,5,6}{\n'
            '  \\draw[line width=1pt] (\\x,0.08) -- (\\x,-0.08) node[below] {$\\x$};\n'
            '}\n'
            '\\coordinate (T1) at (1,%s); \\coordinate (T2) at (2,%s); \\coordinate (T3) at (3,%s);\n'
            '\\coordinate (T4) at (4,%s); \\coordinate (T5) at (5,%s); \\coordinate (T6) at (6,%s);\n'
            '\\coordinate (C1) at (1,%s); \\coordinate (C2) at (2,%s); \\coordinate (C3) at (3,%s);\n'
            '\\coordinate (C4) at (4,%s); \\coordinate (C5) at (5,%s); \\coordinate (C6) at (6,%s);\n'
            '\\draw[line width=1pt] (T1)--(T2)--(T3)--(T4)--(T5)--(T6);\n'
            '\\draw[line width=1pt, dashed] (C1)--(C2)--(C3)--(C4)--(C5)--(C6);\n'
            '\\foreach \\p in {T1,T2,T3,T4,T5,T6,C1,C2,C3,C4,C5,C6}{ \\fill (\\p) circle (1pt); }\n'
            '\\node[above] at (T1) {$%s$}; \\node[below] at (T2) {$%s$}; \\node[above] at (T3) {$%s$};\n'
            '\\node[above] at (T4) {$%s$}; \\node[above] at (T5) {$%s$}; \\node[above] at (T6) {$%s$};\n'
            '\\node[below] at (C1) {$%s$}; \\node[above] at (C2) {$%s$}; \\node[below] at (C3) {$%s$};\n'
            '\\node[below] at (C4) {$%s$}; \\node[below] at (C5) {$%s$}; \\node[below] at (C6) {$%s$};\n'
            '\\draw[line width=1pt] (4.3,3.8) -- (4.9,3.8) node[right] {Thu nhập};\n'
            '\\draw[line width=1pt, dashed] (4.3,3.4) -- (4.9,3.4) node[right] {Chi tiêu};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (
            sy(thu[0]), sy(thu[1]), sy(thu[2]), sy(thu[3]), sy(thu[4]), sy(thu[5]),
            sy(chi[0]), sy(chi[1]), sy(chi[2]), sy(chi[3]), sy(chi[4]), sy(chi[5]),
            thu[0], thu[1], thu[2], thu[3], thu[4], thu[5],
            chi[0], chi[1], chi[2], chi[3], chi[4], chi[5]
        )
        
        noidungcauhoi = (
            '''Một gia đình ghi chép lại tiền thu nhập và tiền chi tiêu (đơn vị: triệu đồng) trong $6$ tháng đầu năm như sau:%s
\\begin{enumEX}[a)]{1}
\\item Vẽ biểu đồ đoạn thẳng kép biểu diễn thu nhập và chi tiêu của gia đình trong $6$ tháng đầu năm.
\\item Tháng nào gia đình bị bội chi (chi vượt thu) và nêu một nguyên nhân thực tế có thể dẫn đến tình trạng này? Tính tổng số tiền gia đình tích lũy được sau $6$ tháng đầu năm.
\\end{enumEX}'''
            % bang
        )
        
        loigiai = (
            '''\\begin{enumEX}[a)]{1}
\\item Biểu đồ đoạn thẳng kép biểu diễn thu nhập và chi tiêu của gia đình trong $6$ tháng đầu năm:%s
\\item Quan sát bảng số liệu và biểu đồ, duy nhất trong Tháng $2$ đường biểu diễn chi tiêu nằm phía trên đường biểu diễn thu nhập ($%s > %s$). Vậy Tháng $2$ gia đình bị bội chi $%s - %s = %s$ triệu đồng (nguyên nhân thực tế thường gặp là do phát sinh nhiều khoản mua sắm, quà biếu vào dịp Tết Nguyên đán).\\\\*
Tổng thu nhập của gia đình trong $6$ tháng là:\\\\*
$%s + %s + %s + %s + %s + %s = %s$ (triệu đồng).\\\\*
Tổng chi tiêu của gia đình trong $6$ tháng là:\\\\*
$%s + %s + %s + %s + %s + %s = %s$ (triệu đồng).\\\\*
Tổng số tiền gia đình tích lũy được sau $6$ tháng đầu năm là:\\\\*
$%s - %s = %s$ (triệu đồng).
\\end{enumEX}'''
            % (
                tikz_lg,
                chi[1], thu[1], chi[1], thu[1], boi_chi,
                thu[0], thu[1], thu[2], thu[3], thu[4], thu[5], tong_thu,
                chi[0], chi[1], chi[2], chi[3], chi[4], chi[5], tong_chi,
                tong_thu, tong_chi, tich_luy
            )
        )
        content = (
            '\\begin{minipage}{\\textwidth}\n'
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
            '\\end{ex}\n\\end{minipage}\n\n'
        )
        return content
