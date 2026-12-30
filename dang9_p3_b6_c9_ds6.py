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
def bt_dang9_p3_b6_c9_ds6(self):
    while True:
        d = random.choice([4, 5, 8, 10])
        c = random.randint(1, d - 2)
        if math.gcd(c, d) != 1:
            continue
        t = random.randint(3, 12)
        k0, n0 = c * t, d * t
        m = random.choice([10, 15, 20, 25, 30])
        fr = Fraction(k0 + m, n0 + m)
        a, b = fr.numerator, fr.denominator
        if b <= 15 and fr != Fraction(c, d) and 20 <= n0 <= 120:
            break
    # Solution explanation using proportion: b*(c*t + m) = a*(d*t + m)
    noidungcauhoi = (
        'Trong $n$ lần thực hiện ban đầu của một thí nghiệm, xác suất thực nghiệm của sự kiện $E$ là $\\dfrac{%d}{%d}$. '
        'Nếu thực hiện thêm $%d$ lần nữa và ở cả $%d$ lần thêm này sự kiện $E$ đều xảy ra, thì xác suất thực nghiệm mới của $E$ trở thành $\\dfrac{%d}{%d}$. '
        'Tìm giá trị của $n$.'
    ) % (c, d, m, m, a, b)
    loigiai = (
        'Ban đầu xác suất thực nghiệm là $\\dfrac{%d}{%d}$ nên đặt $n = %d t$ và số lần xảy ra ban đầu là $k = %d t$ ($t \\in \\mathbb{N}^*$).\\\\\n'
        'Sau khi thêm $%d$ lần đều xảy ra $E$, ta có $\\dfrac{%d t + %d}{%d t + %d} = \\dfrac{%d}{%d}$.\\\\\n'
        'Suy ra $%d(%d t + %d) = %d(%d t + %d) \\Rightarrow %d t + %d = %d t + %d \\Rightarrow %d t = %d \\Rightarrow t = %d$.\\\\\n'
        'Vậy số lần thực hiện ban đầu là $n = %d \\cdot %d = %d$.'
    ) % (
        c, d, d, c,
        m, c, m, d, m, a, b,
        b, c, m, a, d, m, b * c, b * m, a * d, a * m, a * d - b * c, (b - a) * m, t,
        d, t, n0
    )
    return _p3_wrap(noidungcauhoi, str(n0), loigiai)
