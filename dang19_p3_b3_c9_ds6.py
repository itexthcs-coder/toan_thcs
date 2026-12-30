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



def _tikz_bar(labels, values, ticks, x_title='', y_title='', show_vals=True, q_idx=None, step_x=1.08, col_w=0.52):
    n = len(labels)
    max_y = max(ticks)
    h_plot = 3.0
    sy = h_plot / float(max_y)
    x_end = 0.75 + (n - 1) * step_x + 0.85
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
    ]
    for t in ticks:
        yt = t * sy
        if t > 0:
            lines.append('\\draw[line width=0.5pt, dashed] (0,%.2f)--(%.2f,%.2f);' % (yt, x_end - 0.25, yt))
        lines.append('\\draw[line width=0.8pt] (-0.06,%.2f)--(0.06,%.2f);' % (yt, yt))
        lines.append('\\node[left] at (-0.08,%.2f) {$%d$};' % (yt, t))
    lines.append('\\draw[->, line width=1pt] (0,0)--(%.2f,0) node[right] {%s};' % (x_end, x_title))
    lines.append('\\draw[->, line width=1pt] (0,0)--(0,%.2f) node[above] {%s};' % (h_plot + 0.42, y_title))
    for i, (lbl, v) in enumerate(zip(labels, values)):
        xc = 0.75 + i * step_x
        hv = v * sy
        if v > 0:
            lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,0) rectangle (%.2f,%.2f);' % (xc - col_w / 2.0, xc + col_w / 2.0, hv))
        lines.append('\\node[below] at (%.2f,-0.08) {%s};' % (xc, lbl))
        if show_vals:
            lbl_top = '?' if i == q_idx else str(v)
            y_pos = hv + 0.04 if v > 0 else 0.04
            lines.append('\\node[above, fill=white, inner sep=1pt] at (%.2f,%.2f) {$%s$};' % (xc, y_pos, lbl_top))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)


def bt_dang19_p3_b3_c9_ds6(self):
    vals_6 = [random.choice([60, 80, 100]) for _ in range(6)]
    sum6 = sum(vals_6)
    # Chon muc tieu trung binh M sao cho 7*M - sum6 nam trong [20, 160]
    cands_m = [m for m in [70, 80, 90, 100] if 20 <= 7 * m - sum6 <= 160]
    while not cands_m:
        vals_6 = [random.choice([60, 80, 100]) for _ in range(6)]
        sum6 = sum(vals_6)
        cands_m = [m for m in [70, 80, 90, 100] if 20 <= 7 * m - sum6 <= 160]
    m_target = random.choice(cands_m)
    need_cn = 7 * m_target - sum6
    kq_str = str(need_cn)
    vals = vals_6 + [0]
    lbls = ['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN']
    ticks = [0, 20, 40, 60, 80, 100, 120]
    pic = _tikz_bar(lbls, vals, ticks, x_title='Ngày', y_title='Thời gian (phút)', show_vals=True, step_x=0.80, col_w=0.42)
    noidungcauhoi = 'Biểu đồ cột dưới đây cho biết thời gian tự học ở nhà của bạn An từ Thứ Hai đến Chủ nhật (hiện Chủ nhật đang là $0$ phút):\\\\\n%s\nĐể đạt mục tiêu trung bình mỗi ngày trong tuần (cả $7$ ngày) tự học đúng $%d$ phút, bạn An cần học bổ sung bao nhiêu phút vào ngày Chủ nhật?' % (pic, m_target)
    loigiai = 'Tổng thời gian tự học cần đạt cho cả $7$ ngày là: $7 \\cdot %d = %d$ (phút).\\\\\nTổng thời gian từ Thứ Hai đến Thứ Bảy hiện tại là: $%s = %d$ (phút).\\\\\nSố phút cần học bổ sung vào ngày Chủ nhật là: $%d - %d = %d$ (phút). Vậy đáp án là $%d$.' % (m_target, 7 * m_target, ' + '.join(str(x) for x in vals_6), sum6, 7 * m_target, sum6, need_cn, need_cn)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
