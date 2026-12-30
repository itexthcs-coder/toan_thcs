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


def bt_dang19_p4_b2_c9_ds6(self):
    days = ['Thứ Hai', 'Thứ Ba', 'Thứ Tư', 'Thứ Năm', 'Thứ Sáu']
    rows_data = [(random.randint(3, 5), random.randint(1, 3), random.randint(0, 2)) for _ in range(5)]
    h_row = 0.60
    h_tot = 5 * h_row
    w_lbl = 1.9
    max_len = max(sum(r) for r in rows_data)
    w_tot = w_lbl + max_len * 0.42 + 0.35
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round]',
        '\\draw[line width=1pt] (0,0) rectangle (%.2f,%.2f);' % (w_tot, h_tot),
        '\\draw[line width=1pt] (%.2f,0)--(%.2f,%.2f);' % (w_lbl, w_lbl, h_tot),
    ]
    for r in range(1, 5):
        lines.append('\\draw[line width=1pt] (0,%.2f)--(%.2f,%.2f);' % (r * h_row, w_tot, r * h_row))
    for i, (na, nb, nc) in enumerate(rows_data):
        yc = h_tot - (i + 0.5) * h_row
        lines.append('\\node at (%.2f,%.2f) {%s};' % (w_lbl / 2.0, yc, days[i]))
        slot = 0
        for _ in range(na):
            xc = w_lbl + 0.34 + slot * 0.40
            lines.append('\\fill[black] (%.2f,%.2f) circle (0.12);' % (xc, yc))
            slot += 1
        for _ in range(nb):
            xc = w_lbl + 0.34 + slot * 0.40
            lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f)--(%.2f,%.2f)--cycle;' % (xc, yc + 0.12, xc - 0.12, yc - 0.10, xc + 0.12, yc - 0.10))
            slot += 1
        for _ in range(nc):
            xc = w_lbl + 0.34 + slot * 0.40
            lines.append('\\draw[line width=1pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (xc - 0.11, yc - 0.11, xc + 0.11, yc + 0.11))
            slot += 1
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    pic = '\n'.join(lines)
    t_hl = sum(r[0] for r in rows_data)
    t_bt = sum(r[1] for r in rows_data)
    t_khl = sum(r[2] for r in rows_data)
    t_all = t_hl + t_bt + t_khl
    pct_hl = _fmt_dec((Decimal(t_hl * 100) / Decimal(t_all)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
    d_sums = [sum(r) for r in rows_data]
    mx_day = days[d_sums.index(max(d_sums))]
    noidungcauhoi = (
        'Một đơn vị hành chính lắp đặt thiết bị lấy ý kiến đánh giá của người dân về thái độ phục vụ trong một tuần làm việc (mỗi biểu tượng là $1$ lượt đánh giá: $\\bullet$ Hài lòng, $\\triangle$ Bình thường, $\\square$ Không hài lòng):\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Lập bảng thống kê số lượt đánh giá theo từng ngày và tổng hợp cả tuần theo từng mức độ.\n'
        '\\item Cả tuần có bao nhiêu lượt người dân cho ý kiến? Tính tỉ lệ phần trăm số lượt ``Hài lòng\'\' (làm tròn đến chữ số thập phân thứ nhất) và cho biết ngày nào có nhiều lượt đánh giá nhất.\n'
        '\\end{enumEX}'
    ) % pic
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Bảng thống kê cả tuần:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Ngày & Hài lòng ($\\bullet$) & Bình thường ($\\triangle$) & Không hài lòng ($\\square$) & Tổng \\\\\n'
        '\\hline\n'
        'Thứ Hai & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        'Thứ Ba & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        'Thứ Tư & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        'Thứ Năm & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        'Thứ Sáu & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        'Tổng tuần & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\item Cả tuần có $%d$ lượt đánh giá. Tỉ lệ ``Hài lòng\'\' là: $\\dfrac{%d}{%d} \\cdot 100\\%% \\approx %s\\%%$.\\\\\n'
        'Ngày có nhiều lượt đánh giá nhất là %s (với $%d$ lượt).\n'
        '\\end{enumEX}'
    ) % (rows_data[0][0], rows_data[0][1], rows_data[0][2], d_sums[0], rows_data[1][0], rows_data[1][1], rows_data[1][2], d_sums[1], rows_data[2][0], rows_data[2][1], rows_data[2][2], d_sums[2], rows_data[3][0], rows_data[3][1], rows_data[3][2], d_sums[3], rows_data[4][0], rows_data[4][1], rows_data[4][2], d_sums[4], t_hl, t_bt, t_khl, t_all, t_all, t_hl, t_all, pct_hl, mx_day, max(d_sums))
    return _p4_wrap(noidungcauhoi, loigiai)
