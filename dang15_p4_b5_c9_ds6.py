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
def _tikz_spinner(sectors, arrow_idx=None, r_outer=1.68, lbl_ratio=0.69):
    n = len(sectors)
    step = 360.0 / float(n)
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
        '\\draw[line width=1pt] (0,0) circle (%.2f);' % r_outer,
    ]
    for i, lbl in enumerate(sectors):
        ang = 90.0 - i * step
        ang_mid = 90.0 - (i + 0.5) * step
        rad_a = math.radians(ang)
        rad_m = math.radians(ang_mid)
        x1, y1 = 0.16 * math.cos(rad_a), 0.16 * math.sin(rad_a)
        x2, y2 = r_outer * math.cos(rad_a), r_outer * math.sin(rad_a)
        lines.append('\\draw[line width=0.8pt] (%.3f,%.3f)--(%.3f,%.3f);' % (x1, y1, x2, y2))
        xt, yt = lbl_ratio * r_outer * math.cos(rad_m), lbl_ratio * r_outer * math.sin(rad_m)
        lines.append('\\node at (%.3f,%.3f) {\\scriptsize %s};' % (xt, yt, lbl))
    lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (0,0) circle (0.16);')
    if arrow_idx is not None:
        ang_arr = 90.0 - (arrow_idx + 0.5) * step
        rad_arr = math.radians(ang_arr)
        ax1, ay1 = (r_outer + 0.52) * math.cos(rad_arr), (r_outer + 0.52) * math.sin(rad_arr)
        ax2, ay2 = (r_outer + 0.05) * math.cos(rad_arr), (r_outer + 0.05) * math.sin(rad_arr)
        lines.append('\\draw[->, line width=1.6pt] (%.3f,%.3f)--(%.3f,%.3f);' % (ax1, ay1, ax2, ay2))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang15_p4_b5_c9_ds6(self):
    nums = list(range(1, 13))
    random.shuffle(nums)
    arr_idx = random.randint(0, 11)
    hit = nums[arr_idx]
    k_div = random.choice([12, 10])
    m_mult = random.choice([5, 7])
    e1 = [v for v in range(1, 13) if k_div % v == 0]
    e2 = [v for v in range(1, 13) if v % 2 == 1]
    e3 = [v for v in range(1, 13) if v % m_mult == 0]
    e1_and_e2 = [v for v in e1 if v in e2]
    e1_and_e3 = [v for v in e1 if v in e3]
    # Make sure e1_and_e3 is empty when k_div=12 & m_mult in {5,7}, or k_div=10 & m_mult=7
    while e1_and_e3:
        m_mult = 7
        e3 = [v for v in range(1, 13) if v % m_mult == 0]
        e1_and_e3 = [v for v in e1 if v in e3]
    secs_str = ['$%d$' % v for v in nums]
    pic = _tikz_spinner(secs_str, arrow_idx=arr_idx, r_outer=1.72, lbl_ratio=0.73)
    noidungcauhoi = (
        'Quay tấm bìa hình tròn chia thành $12$ hình quạt bằng nhau đánh số từ $1$ đến $12$ như hình vẽ (hình dưới minh họa một lần quay):\\\\\n%s\n'
        'Xét ba sự kiện sau:\\\\\n'
        '- $E_1$: “Mũi tên chỉ vào ô ghi số là ước của $%d$”;\\\\\n'
        '- $E_2$: “Mũi tên chỉ vào ô ghi số lẻ”;\\\\\n'
        '- $E_3$: “Mũi tên chỉ vào ô ghi số chia hết cho $%d$”.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Liệt kê tập hợp các kết quả thuận lợi của từng sự kiện $E_1, E_2, E_3$.\n'
        '\\item Với kết quả mũi tên dừng trên hình vẽ, cho biết trong ba sự kiện trên, những sự kiện nào xảy ra?\n'
        '\\item Chứng tỏ rằng có kết quả để cả $E_1$ và $E_2$ cùng xảy ra, nhưng không có kết quả nào để cả $E_1$ và $E_3$ cùng xảy ra.\n'
        '\\end{enumEX}'
    ) % (pic, k_div, m_mult)
    occurred = []
    if hit in e1:
        occurred.append('$E_1$')
    if hit in e2:
        occurred.append('$E_2$')
    if hit in e3:
        occurred.append('$E_3$')
    occ_txt = ', '.join(occurred) if occurred else 'không có sự kiện nào trong ba sự kiện trên'
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Từ $1$ đến $12$:\\\\\n'
        '- Tập kết quả của $E_1$ (ước của $%d$): $\\{%s\\}$.\\\\\n'
        '- Tập kết quả của $E_2$ (số lẻ): $\\{%s\\}$.\\\\\n'
        '- Tập kết quả của $E_3$ (chia hết cho $%d$): $\\{%s\\}$.\n'
        '\\item Trên hình vẽ, mũi tên dừng ở ô số $%d$, do đó các sự kiện xảy ra là: %s.\n'
        '\\item Giao của tập $E_1$ và $E_2$ là $\\{%s\\}$ (khác rỗng), nên nếu mũi tên dừng vào các ô này thì cả $E_1$ và $E_2$ cùng xảy ra.\\\\\n'
        'Ngược lại, tập $E_1$ và tập $E_3$ không có phần tử nào chung (vì các bội của $%d$ từ $1$ đến $12$ đều không là ước của $%d$), nên không bao giờ cả $E_1$ và $E_3$ cùng xảy ra.\n'
        '\\end{enumEX}'
    ) % (
        k_div, '; '.join(str(x) for x in e1),
        '; '.join(str(x) for x in e2),
        m_mult, '; '.join(str(x) for x in e3),
        hit, occ_txt,
        '; '.join(str(x) for x in e1_and_e2),
        m_mult, k_div
    )
    return _p4_wrap(noidungcauhoi, loigiai)
