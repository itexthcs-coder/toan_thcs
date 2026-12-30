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
def _tikz_two_spinners_arr(sec1, sec2, arr1, arr2, r_outer=1.35, lbl_ratio=0.66):
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
    ]
    centers = [(0.0, 'Tấm bìa $A$', sec1, arr1), (4.6, 'Tấm bìa $B$', sec2, arr2)]
    for cx, title, secs, arr_idx in centers:
        n = len(secs)
        step = 360.0 / float(n)
        lines.append('\\draw[line width=1pt] (%.2f,0) circle (%.2f);' % (cx, r_outer))
        for i, lbl in enumerate(secs):
            ang = 90.0 - i * step
            ang_mid = 90.0 - (i + 0.5) * step
            rad_a = math.radians(ang)
            rad_m = math.radians(ang_mid)
            x1, y1 = cx + 0.14 * math.cos(rad_a), 0.14 * math.sin(rad_a)
            x2, y2 = cx + r_outer * math.cos(rad_a), r_outer * math.sin(rad_a)
            lines.append('\\draw[line width=0.8pt] (%.3f,%.3f)--(%.3f,%.3f);' % (x1, y1, x2, y2))
            xt, yt = cx + lbl_ratio * r_outer * math.cos(rad_m), lbl_ratio * r_outer * math.sin(rad_m)
            lines.append('\\node at (%.3f,%.3f) {\\scriptsize $%s$};' % (xt, yt, lbl))
        lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,0) circle (0.14);' % cx)
        ang_arr = 90.0 - (arr_idx + 0.5) * step
        rad_arr = math.radians(ang_arr)
        ax1, ay1 = cx + (r_outer + 0.45) * math.cos(rad_arr), (r_outer + 0.45) * math.sin(rad_arr)
        ax2, ay2 = cx + (r_outer + 0.04) * math.cos(rad_arr), (r_outer + 0.04) * math.sin(rad_arr)
        lines.append('\\draw[->, line width=1.5pt] (%.3f,%.3f)--(%.3f,%.3f);' % (ax1, ay1, ax2, ay2))
        lines.append('\\node[below] at (%.2f,%.2f) {%s};' % (cx, -(r_outer + 0.20), title))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang10_p4_b5_c9_ds6(self):
    primes = {2, 3, 5, 7, 11, 13, 17, 19}
    while True:
        sec1 = random.sample(range(1, 9), 4)
        sec2 = random.sample(range(1, 10), 4)
        arr1 = random.randint(0, 3)
        arr2 = random.randint(0, 3)
        x0, y0 = sec1[arr1], sec2[arr2]
        pairs = [(x, y) for x in sec1 for y in sec2]
        p_primes = [(x, y) for x, y in pairs if (x + y) in primes]
        k_thr = random.choice([12, 15, 16])
        if 4 <= len(p_primes) <= 10:
            break
    pic = _tikz_two_spinners_arr([str(v) for v in sec1], [str(v) for v in sec2], arr1, arr2)
    ev1 = ((x0 + y0) % 2 == 1)
    ev2 = (x0 * y0 >= k_thr)
    ev3 = (abs(x0 - y0) % 2 == 0)
    noidungcauhoi = (
        'Cho hai tấm bìa hình tròn $A$ và $B$, mỗi tấm chia thành $4$ hình quạt bằng nhau ghi các số như hình vẽ (hình dưới minh họa một lần quay hai tấm bìa):\\\\\n%s\n'
        'Ghi lại cặp kết quả $(x; y)$ với $x$ là số mũi tên chỉ ở tấm bìa $A$, $y$ là số mũi tên chỉ ở tấm bìa $B$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Liệt kê tất cả $16$ cặp kết quả $(x; y)$ có thể xảy ra.\n'
        '\\item Với kết quả minh họa trên hình vẽ, cho biết trong ba sự kiện sau, sự kiện nào xảy ra, sự kiện nào không xảy ra: “$x + y$ là số lẻ”; “$x \\cdot y \\ge %d$”; “$|x - y|$ chia hết cho $2$”.\n'
        '\\item Liệt kê các cặp $(x; y)$ để tổng $x + y$ là số nguyên tố.\n'
        '\\end{enumEX}'
    ) % (pic, k_thr)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tất cả $16$ cặp $(x; y)$ có thể xảy ra là:\\\\\n%s.\n'
        '\\item Trên hình vẽ thu được cặp $(x; y) = (%d; %d)$:\\\\\n'
        '- Vì $x + y = %d + %d = %d$ là %s nên sự kiện “$x + y$ là số lẻ” %s.\\\\\n'
        '- Vì $x \\cdot y = %d \\cdot %d = %d$ nên sự kiện “$x \\cdot y \\ge %d$” %s.\\\\\n'
        '- Vì $|x - y| = |%d - %d| = %d$ nên sự kiện “$|x - y|$ chia hết cho $2$” %s.\n'
        '\\item Các cặp $(x; y)$ có tổng $x + y$ là số nguyên tố gồm:\\\\\n%s (có $%d$ cặp).\n'
        '\\end{enumEX}'
    ) % (
        ', '.join('(%d; %d)' % p for p in pairs),
        x0, y0,
        x0, y0, x0 + y0, 'số lẻ' if ev1 else 'số chẵn', 'xảy ra' if ev1 else 'không xảy ra',
        x0, y0, x0 * y0, k_thr, 'xảy ra' if ev2 else 'không xảy ra',
        x0, y0, abs(x0 - y0), 'xảy ra' if ev3 else 'không xảy ra',
        ', '.join('(%d; %d)' % p for p in p_primes), len(p_primes)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
