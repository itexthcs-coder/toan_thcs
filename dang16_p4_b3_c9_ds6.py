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

def _tikz_bar(labels, values, ticks, x_title='', y_title='', show_vals=True, q_idx=None, step_x=1.08, col_w=0.52, scale=1.0, wrap_center=True):
    n = len(labels)
    max_y = max(ticks)
    h_plot = 3.0
    sy = h_plot / float(max_y)
    x_end = 0.75 + (n - 1) * step_x + 0.85
    lines = []
    if wrap_center:
        lines.append('\\begin{center}')
    lines.append('\\begin{tikzpicture}[scale=%.2f, font=\\footnotesize, line join=round, line cap=round, >=stealth]' % scale)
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
    if wrap_center:
        lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang16_p4_b3_c9_ds6(self):
    while True:
        d1 = [random.randint(15, 25) for _ in range(4)]
        d2 = [random.randint(12, 22) for _ in range(4)]
        tot_cls = [d1[i] + d2[i] for i in range(4)]
        if len(set(tot_cls)) == 4:
            break
    lbls = ['6A', '6B', '6C', '6D']
    top_tick = ((max(tot_cls) + 9) // 10 + 1) * 10
    ticks = [i * 10 for i in range(top_tick // 10 + 1)]
    pic = _tikz_bar(lbls, tot_cls, ticks, x_title='Lớp', y_title='Số phong bao', show_vals=True)
    mx = max(tot_cls)
    mx_cls = lbls[tot_cls.index(mx)]
    grand = sum(tot_cls)
    profit_per = random.choice([8, 10, 12])
    total_money = grand * profit_per
    goal = ((total_money // 100) + random.choice([2, 3])) * 100
    diff_goal = goal - total_money
    noidungcauhoi = (
        'Nhằm gây quỹ từ thiện cho học sinh vùng cao, bốn lớp khối $6$ tự thiết kế và bán phong bao lì xì trong hai ngày đầu tuần theo bảng sau (đơn vị: chiếc):\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Lớp & 6A & 6B & 6C & 6D \\\\\n'
        '\\hline\n'
        'Ngày 1 & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        'Ngày 2 & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Lập bảng thống kê tổng số phong bao mỗi lớp bán được trong cả hai ngày và vẽ biểu đồ cột biểu diễn kết quả đó; cho biết lớp nào bán được nhiều nhất.\n'
        '\\item Biết mỗi phong bao bán ra đóng góp được $%d$ nghìn đồng tiền lãi vào quỹ và mục tiêu cả khối đặt ra là $%d$ nghìn đồng. Hỏi tổng số tiền lãi thu được còn thiếu bao nhiêu nghìn đồng để đạt mục tiêu?\n'
        '\\end{enumEX}'
    ) % (d1[0], d1[1], d1[2], d1[3], d2[0], d2[1], d2[2], d2[3], profit_per, goal)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tổng số phong bao mỗi lớp bán được trong hai ngày:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Lớp & 6A & 6B & 6C & 6D \\\\\n'
        '\\hline\n'
        'Tổng số phong bao & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Biểu đồ cột biểu diễn tổng số phong bao bán được:\\\\\n%s\n'
        'Lớp bán được nhiều phong bao nhất là lớp %s ($%d$ chiếc).\n'
        '\\item Tổng số phong bao cả khối bán được là: $%d + %d + %d + %d = %d$ (chiếc).\\\\\n'
        'Tổng số tiền lãi thu được là: $%d \\cdot %d = %d$ (nghìn đồng).\\\\\n'
        'Số tiền còn thiếu so với mục tiêu là: $%d - %d = %d$ (nghìn đồng).\n'
        '\\end{enumEX}'
    ) % (
        tot_cls[0], tot_cls[1], tot_cls[2], tot_cls[3], pic, mx_cls, mx,
        tot_cls[0], tot_cls[1], tot_cls[2], tot_cls[3], grand,
        grand, profit_per, total_money, goal, total_money, diff_goal
    )
    return _p4_wrap(noidungcauhoi, loigiai)
