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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def _tikz_tally_table(headers, counts):
    n_cols = len(headers)
    cw = 2.55
    total_w = n_cols * cw
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
        '\\draw[line width=1pt] (0,0) rectangle (%.2f,1.45);' % total_w,
        '\\draw[line width=0.8pt] (0,0.85)--(%.2f,0.85);' % total_w,
    ]
    for c in range(1, n_cols):
        lines.append('\\draw[line width=0.8pt] (%.2f,0)--(%.2f,1.45);' % (c * cw, c * cw))
    for idx, (hdr, cnt) in enumerate(zip(headers, counts)):
        xc = idx * cw
        lines.append('\\node at (%.2f,1.15) {%s};' % (xc + cw / 2.0, hdr))
        groups = cnt // 5
        rem = cnt % 5
        n_blocks = groups + (1 if rem > 0 else 0)
        start_x = xc + (cw - n_blocks * 0.56) / 2.0 + 0.06
        for g in range(groups):
            gx = start_x + g * 0.56
            for b in range(4):
                bx = gx + b * 0.10
                lines.append('\\draw[line width=0.8pt] (%.3f,0.18)--(%.3f,0.66);' % (bx, bx))
            lines.append('\\draw[line width=0.9pt] (%.3f,0.22)--(%.3f,0.62);' % (gx - 0.05, gx + 0.35))
        if rem > 0:
            gx = start_x + groups * 0.56
            for b in range(rem):
                bx = gx + b * 0.10
                lines.append('\\draw[line width=0.8pt] (%.3f,0.18)--(%.3f,0.66);' % (bx, bx))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang4_p3_b6_c9_ds6(self):
    while True:
        c0 = random.randint(4, 15)
        c1 = random.randint(4, 15)
        c2 = random.randint(4, 15)
        c3 = random.randint(4, 15)
        n = c0 + c1 + c2 + c3
        if n in (20, 25, 40, 50) and ((c0 + c2) * 100) % n == 0:
            pct = ((c0 + c2) * 100) // n
            if 10 <= pct <= 90:
                break
    pic = _tikz_tally_table(['Loại $A$', 'Loại $B$', 'Loại $C$', 'Loại $D$'], [c0, c1, c2, c3])
    noidungcauhoi = (
        'Thực hiện chọn ngẫu nhiên nhiều lần một đối tượng từ tập $\\{A; B; C; D\\}$ và ghi lại bằng bảng kiểm đếm (mỗi bó $5$ gạch ứng với $5$ lần) như hình vẽ:\\\\\n%s\n'
        'Xác suất thực nghiệm của sự kiện “Thu được kết quả $A$ hoặc $C$” bằng bao nhiêu phần trăm? (Chỉ ghi phần số nguyên).'
    ) % pic
    loigiai = (
        'Đếm các vạch kiểm đếm: $A$ có $%d$ lần, $B$ có $%d$ lần, $C$ có $%d$ lần, $D$ có $%d$ lần.\\\\\n'
        'Tổng số lần thực hiện là: $%d + %d + %d + %d = %d$.\\\\\n'
        'Số lần thu được $A$ hoặc $C$ là $%d + %d = %d$.\\\\\n'
        'Xác suất thực nghiệm cần tìm là $\\dfrac{%d}{%d} = %d\\%%$. Vậy đáp án là $%d$.'
    ) % (c0, c1, c2, c3, c0, c1, c2, c3, n, c0, c2, c0 + c2, c0 + c2, n, pct, pct)
    return _p3_wrap(noidungcauhoi, str(pct), loigiai)
