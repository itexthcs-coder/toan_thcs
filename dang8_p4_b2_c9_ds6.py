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
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang8_p4_b2_c9_ds6(self):
    rows_data = [(random.randint(2, 4), random.randint(1, 3), random.randint(1, 2)) for _ in range(4)]
    # dam bao tong = 20 de phan tram dep
    tot_now = sum(sum(r) for r in rows_data)
    while tot_now != 20:
        rows_data = [(random.randint(2, 4), random.randint(1, 3), random.randint(1, 2)) for _ in range(4)]
        tot_now = sum(sum(r) for r in rows_data)
    lbls = ['Đợt $1$', 'Đợt $2$', 'Đợt $3$', 'Đợt $4$']
    h_row = 0.62
    h_tot = 4 * h_row
    w_lbl = 1.65
    max_len = max(sum(r) for r in rows_data)
    w_tot = w_lbl + max_len * 0.44 + 0.35
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round]',
        '\\draw[line width=1pt] (0,0) rectangle (%.2f,%.2f);' % (w_tot, h_tot),
        '\\draw[line width=1pt] (%.2f,0)--(%.2f,%.2f);' % (w_lbl, w_lbl, h_tot),
    ]
    for r in range(1, 4):
        lines.append('\\draw[line width=1pt] (0,%.2f)--(%.2f,%.2f);' % (r * h_row, w_tot, r * h_row))
    for i, (na, nb, nc) in enumerate(rows_data):
        yc = h_tot - (i + 0.5) * h_row
        lines.append('\\node at (%.2f,%.2f) {%s};' % (w_lbl / 2.0, yc, lbls[i]))
        slot = 0
        for _ in range(na):
            xc = w_lbl + 0.36 + slot * 0.42
            lines.append('\\fill[black] (%.2f,%.2f) circle (0.13);' % (xc, yc))
            slot += 1
        for _ in range(nb):
            xc = w_lbl + 0.36 + slot * 0.42
            lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f)--(%.2f,%.2f)--cycle;' % (xc, yc + 0.13, xc - 0.13, yc - 0.11, xc + 0.13, yc - 0.11))
            slot += 1
        for _ in range(nc):
            xc = w_lbl + 0.36 + slot * 0.42
            lines.append('\\draw[line width=1pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (xc - 0.12, yc - 0.12, xc + 0.12, yc + 0.12))
            slot += 1
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    pic = '\n'.join(lines)
    ta = sum(r[0] for r in rows_data)
    tb = sum(r[1] for r in rows_data)
    tc = sum(r[2] for r in rows_data)
    pa = ta * 100 // 20
    pb = tb * 100 // 20
    pc = tc * 100 // 20
    noidungcauhoi = (
        'Biểu đồ tranh dưới đây ghi lại kết quả phân loại qua $4$ đợt thử nghiệm (mỗi kí hiệu ứng với $1$ lần: $\\bullet$ là loại $I$, $\\triangle$ là loại $II$, $\\square$ là loại $III$):\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chuyển dữ liệu từ biểu đồ tranh trên thành bảng thống kê hai chiều ghi rõ số lượt từng loại ở mỗi đợt và cột tổng cộng.\n'
        '\\item Tính tỉ lệ phần trăm của từng loại $I, II, III$ trong tổng số $20$ lần thử nghiệm.\n'
        '\\end{enumEX}'
    ) % pic
    rsums = [sum(r) for r in rows_data]
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Bảng thống kê hai chiều:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Đợt & Loại $I$ ($\\bullet$) & Loại $II$ ($\\triangle$) & Loại $III$ ($\\square$) & Tổng \\\\\n'
        '\\hline\n'
        'Đợt $1$ & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        'Đợt $2$ & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        'Đợt $3$ & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        'Đợt $4$ & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        'Tổng cộng & $%d$ & $%d$ & $%d$ & $20$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\item Tỉ lệ phần trăm của từng loại:\\\\\n'
        '- Loại $I$: $\\dfrac{%d}{20} \\cdot 100\\%% = %d\\%%$;\\\\\n'
        '- Loại $II$: $\\dfrac{%d}{20} \\cdot 100\\%% = %d\\%%$;\\\\\n'
        '- Loại $III$: $\\dfrac{%d}{20} \\cdot 100\\%% = %d\\%%$.\n'
        '\\end{enumEX}'
    ) % (rows_data[0][0], rows_data[0][1], rows_data[0][2], rsums[0], rows_data[1][0], rows_data[1][1], rows_data[1][2], rsums[1], rows_data[2][0], rows_data[2][1], rows_data[2][2], rsums[2], rows_data[3][0], rows_data[3][1], rows_data[3][2], rsums[3], ta, tb, tc, ta, pa, tb, pb, tc, pc)
    return _p4_wrap(noidungcauhoi, loigiai)
