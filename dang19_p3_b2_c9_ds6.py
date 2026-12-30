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


def bt_dang19_p3_b2_c9_ds6(self):
    days = ['Thứ Hai', 'Thứ Ba', 'Thứ Tư', 'Thứ Năm']
    rows_data = [(random.randint(3, 5), random.randint(1, 3), random.randint(0, 2)) for _ in range(4)]
    h_row = 0.62
    h_tot = 4 * h_row
    w_lbl = 1.9
    max_len = max(sum(r) for r in rows_data)
    w_tot = w_lbl + max_len * 0.42 + 0.35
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
    s5_hl = random.randint(2, 4)
    s5_bt = random.randint(1, 2)
    s5_khl = random.randint(0, 1)
    tot_hl = t_hl + s5_hl
    tot_bt = t_bt + s5_bt
    tot_khl = t_khl + s5_khl
    score = 2 * tot_hl + 1 * tot_bt - 1 * tot_khl
    kq_str = str(score)
    noidungcauhoi = 'Kết quả đánh giá mức độ phục vụ từ Thứ Hai đến Thứ Năm được biểu diễn bằng biểu đồ tranh (mỗi kí hiệu ứng với $1$ lượt: $\\bullet$ Hài lòng $+2$ điểm, $\\triangle$ Bình thường $+1$ điểm, $\\square$ Không hài lòng $-1$ điểm):\\\\\n%s\nBiết thêm riêng ngày Thứ Sáu ghi nhận được $%d$ lượt Hài lòng, $%d$ lượt Bình thường và $%d$ lượt Không hài lòng. Tính tổng số điểm đánh giá của cả $5$ ngày làm việc.' % (pic, s5_hl, s5_bt, s5_khl)
    loigiai = 'Trong $4$ ngày đầu có $%d$ lượt Hài lòng, $%d$ lượt Bình thường và $%d$ lượt Không hài lòng.\\\\\nCộng thêm ngày Thứ Sáu, cả tuần có: $%d$ lượt Hài lòng, $%d$ lượt Bình thường và $%d$ lượt Không hài lòng.\\\\\nTổng điểm đánh giá là: $2 \\cdot %d + 1 \\cdot %d - 1 \\cdot %d = %d$. Vậy đáp án là $%d$.' % (t_hl, t_bt, t_khl, tot_hl, tot_bt, tot_khl, tot_hl, tot_bt, tot_khl, score, score)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
