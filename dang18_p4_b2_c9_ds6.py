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



def _tikz_picto(rows, icon='circle', note='', w_lbl=2.1):
    n_rows = len(rows)
    max_icons = max(fc + (1 if hf else 0) for _, fc, hf in rows)
    w_tot = w_lbl + max(3, max_icons) * 0.54 + 0.35
    h_row = 0.62
    h_tot = n_rows * h_row
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round]',
        '\\draw[line width=1pt] (0,0) rectangle (%.2f,%.2f);' % (w_tot, h_tot),
        '\\draw[line width=1pt] (%.2f,0)--(%.2f,%.2f);' % (w_lbl, w_lbl, h_tot),
    ]
    for r in range(1, n_rows):
        y_line = r * h_row
        lines.append('\\draw[line width=1pt] (0,%.2f)--(%.2f,%.2f);' % (y_line, w_tot, y_line))
    for i, (lbl, fc, hf) in enumerate(rows):
        yc = h_tot - (i + 0.5) * h_row
        lines.append('\\node at (%.2f,%.2f) {%s};' % (w_lbl / 2.0, yc, lbl))
        for j in range(fc):
            xc = w_lbl + 0.42 + j * 0.52
            if icon == 'circle':
                lines.append('\\fill[black] (%.2f,%.2f) circle (0.14);' % (xc, yc))
            elif icon == 'square':
                lines.append('\\fill[black] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (xc - 0.13, yc - 0.13, xc + 0.13, yc + 0.13))
            else:
                lines.append('\\fill[black] (%.2f,%.2f)--(%.2f,%.2f)--(%.2f,%.2f)--cycle;' % (xc, yc + 0.14, xc - 0.14, yc - 0.12, xc + 0.14, yc - 0.12))
        if hf:
            xc = w_lbl + 0.42 + fc * 0.52
            lines.append('\\fill[black] (%.2f,%.2f) ++(90:0.14) arc (90:270:0.14) -- cycle;' % (xc, yc))
            lines.append('\\draw[line width=1pt] (%.2f,%.2f) circle (0.14);' % (xc, yc))
    if note:
        lines.append('\\node[below] at (%.2f,-0.12) {%s};' % (w_tot / 2.0, note))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)


def bt_dang18_p4_b2_c9_ds6(self):
    k = random.choice([4, 6, 8])
    c1 = random.randint(2, 4)
    c2 = random.randint(1, 3)
    c3 = 10 - 1 - c1 - c2
    while c3 < 1:
        c1 -= 1
        c3 = 10 - 1 - c1 - c2
    rows = [
        ('Rửa tay bằng xà phòng', c1, True),
        ('Chỉ rửa nước sạch', c2, True),
        ('Không rửa tay', c3, False),
    ]
    pic = _tikz_picto(rows, icon='circle', note='(Mỗi hình tròn nguyên ứng với $%d$ học sinh)' % k, w_lbl=3.7)
    v1 = c1 * k + k // 2
    v2 = c2 * k + k // 2
    v3 = c3 * k
    tot = v1 + v2 + v3
    p1 = v1 * 100 // tot
    p2 = v2 * 100 // tot
    p3 = v3 * 100 // tot
    noidungcauhoi = (
        'Một trường học tiến hành khảo sát thói quen rửa tay trước khi ăn của các học sinh và biểu diễn kết quả bằng biểu đồ tranh dưới đây (nửa hình tròn ứng với một nửa giá trị của hình tròn nguyên):\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Từ biểu đồ tranh trên, hãy lập bảng thống kê ghi rõ số học sinh ở từng nhóm và tổng số học sinh được điều tra.\n'
        '\\item Tính tỉ lệ phần trăm của từng nhóm trên tổng số học sinh và cho biết tỉ lệ học sinh chưa sử dụng xà phòng khi rửa tay (gồm nhóm chỉ rửa nước sạch và không rửa tay) là bao nhiêu phần trăm?\n'
        '\\end{enumEX}'
    ) % pic
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Mỗi nửa hình tròn ứng với $%d : 2 = %d$ học sinh. Số học sinh ở từng nhóm là:\\\\\n'
        '- Rửa tay bằng xà phòng: $%d \\cdot %d + %d = %d$ (học sinh);\\\\\n'
        '- Chỉ rửa nước sạch: $%d \\cdot %d + %d = %d$ (học sinh);\\\\\n'
        '- Không rửa tay: $%d \\cdot %d = %d$ (học sinh).\\\\\n'
        'Bảng thống kê:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|}\n'
        '\\hline\n'
        'Thói quen trước khi ăn & Số học sinh & Tỉ lệ phần trăm \\\\\n'
        '\\hline\n'
        'Rửa tay bằng xà phòng & $%d$ & $%d\\%%$ \\\\\n'
        '\\hline\n'
        'Chỉ rửa nước sạch & $%d$ & $%d\\%%$ \\\\\n'
        '\\hline\n'
        'Không rửa tay & $%d$ & $%d\\%%$ \\\\\n'
        '\\hline\n'
        'Tổng cộng & $%d$ & $100\\%%$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\item Tỉ lệ phần trăm từng nhóm như bảng trên.\\\\\n'
        'Số học sinh chưa sử dụng xà phòng khi rửa tay là: $%d + %d = %d$ (học sinh), chiếm tỉ lệ $%d\\%% + %d\\%% = %d\\%%$.\n'
        '\\end{enumEX}'
    ) % (k, k // 2, c1, k, k // 2, v1, c2, k, k // 2, v2, c3, k, v3, v1, p1, v2, p2, v3, p3, tot, v2, v3, v2 + v3, p2, p3, p2 + p3)
    return _p4_wrap(noidungcauhoi, loigiai)
