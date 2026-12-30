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


def bt_dang10_p3_b3_c9_ds6(self):
    base = random.choice([100, 200])
    ex = random.sample([10, 15, 20, 25, 30, 35, 40], 4)
    vals = [base + e for e in ex]
    lbls = ['$T_1$', '$T_2$', '$T_3$', '$T_4$']
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
    ]
    y_map = [(0, 0.0), (base, 0.6), (base + 10, 1.2), (base + 20, 1.8), (base + 30, 2.4), (base + 40, 3.0)]
    x_end = 4.8
    for val_t, yt in y_map:
        if val_t > 0:
            lines.append('\\draw[line width=0.5pt, dashed] (0,%.2f)--(%.2f,%.2f);' % (yt, x_end - 0.25, yt))
        lines.append('\\draw[line width=0.8pt] (-0.06,%.2f)--(0.06,%.2f);' % (yt, yt))
        lines.append('\\node[left] at (-0.08,%.2f) {$%d$};' % (yt, val_t))
    lines.append('\\draw[->, line width=1pt] (0,0)--(%.2f,0) node[right] {Mốc};' % x_end)
    lines.append('\\draw[->, line width=1pt] (0,0)--(0,3.45) node[above] {Giá trị};')
    for i, (lbl, v) in enumerate(zip(lbls, vals)):
        xc = 0.8 + i * 1.05
        hv = 0.6 + (v - base) * 0.06
        lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,0) rectangle (%.2f,%.2f);' % (xc - 0.26, xc + 0.26, hv))
        lines.append('\\node[below] at (%.2f,-0.08) {%s};' % (xc, lbl))
        lines.append('\\node[above, fill=white, inner sep=1pt] at (%.2f,%.2f) {$%d$};' % (xc, hv + 0.04, v))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    pic = '\n'.join(lines)
    ans = sum(ex)
    kq_str = str(ans)
    noidungcauhoi = 'Quan sát biểu đồ cột có đoạn trục đứng từ $0$ đến $%d$ được thu gọn sau đây:\\\\\n%s\nTính tổng phần giá trị vượt quá mốc $%d$ của cả bốn cột (tức tổng các hiệu $T_i - %d$).' % (base, pic, base, base)
    loigiai = 'Phần vượt quá mốc $%d$ của bốn cột lần lượt là $%d, %d, %d, %d$.\\\\\nTổng của chúng là: $%d + %d + %d + %d = %d$. Vậy đáp án là $%d$.' % (base, ex[0], ex[1], ex[2], ex[3], ex[0], ex[1], ex[2], ex[3], ans, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
