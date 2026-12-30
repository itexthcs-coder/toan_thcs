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
def bt_dang9_p4_b6_c9_ds6(self):
    while True:
        seq = [random.choice(['S', 'N']) for _ in range(24)]
        b1, b2, b3 = seq[:8], seq[8:16], seq[16:]
        c1, c2, c3 = b1.count('N'), b2.count('N'), b3.count('N')
        if len({c1, c2, c3}) == 3 and 8 <= seq.count('N') <= 16:
            break
    n_tot = seq.count('N')
    s_tot = seq.count('S')
    fn, fs = Fraction(n_tot, 24), Fraction(s_tot, 24)
    fmt = lambda k, d: ('\\dfrac{%d}{%d}' % (Fraction(k, d).numerator, Fraction(k, d).denominator), _fmt_dec(Decimal(k * 100) / Decimal(d)))
    f1, p1 = fmt(c1, 8)
    f2, p2 = fmt(c2, 8)
    f3, p3 = fmt(c3, 8)
    best_i = 1 if c1 > c2 and c1 > c3 else (2 if c2 > c3 else 3)
    noidungcauhoi = (
        'Tung một đồng xu cân đối liên tiếp $24$ lần ($S$: sấp, $N$: ngửa) và ghi lại dãy kết quả theo thứ tự (chia làm $3$ đợt, mỗi đợt $8$ lần tung):\\\\\n'
        'Đợt $1$: \\texttt{%s}\\\\\n'
        'Đợt $2$: \\texttt{%s}\\\\\n'
        'Đợt $3$: \\texttt{%s}\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính xác suất thực nghiệm (dạng phân số tối giản) xuất hiện mặt Ngửa ($N$) và mặt Sấp ($S$) trên toàn bộ $24$ lần tung.\n'
        '\\item Tính xác suất thực nghiệm xuất hiện mặt Ngửa ($N$) trong từng đợt ($8$ lần tung) và cho biết đợt nào có xác suất thực nghiệm mặt Ngửa cao nhất?\n'
        '\\end{enumEX}'
    ) % (' '.join(b1), ' '.join(b2), ' '.join(b3))
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trong $24$ lần tung có $%d + %d + %d = %d$ lần ra $N$ và $24 - %d = %d$ lần ra $S$.\\\\\n'
        'Xác suất thực nghiệm mặt $N$ là $\\dfrac{%d}{24} = \\dfrac{%d}{%d}$; mặt $S$ là $\\dfrac{%d}{24} = \\dfrac{%d}{%d}$.\n'
        '\\item Tính theo từng đợt $8$ lần:\\\\\n'
        '- Đợt $1$: có $%d$ lần $N$, xác suất là $\\dfrac{%d}{8} = %s = %s\\%%$.\\\\\n'
        '- Đợt $2$: có $%d$ lần $N$, xác suất là $\\dfrac{%d}{8} = %s = %s\\%%$.\\\\\n'
        '- Đợt $3$: có $%d$ lần $N$, xác suất là $\\dfrac{%d}{8} = %s = %s\\%%$.\\\\\n'
        'Đợt $%d$ có xác suất thực nghiệm mặt Ngửa cao nhất.\n'
        '\\end{enumEX}'
    ) % (
        c1, c2, c3, n_tot, n_tot, s_tot,
        n_tot, fn.numerator, fn.denominator, s_tot, fs.numerator, fs.denominator,
        c1, c1, f1, p1,
        c2, c2, f2, p2,
        c3, c3, f3, p3,
        best_i
    )
    return _p4_wrap(noidungcauhoi, loigiai)
