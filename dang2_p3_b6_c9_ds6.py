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
def bt_dang2_p3_b6_c9_ds6(self):
    while True:
        n0 = random.choice([20, 25, 30, 40, 50])
        k0 = random.randint(4, n0 // 2)
        b = random.choice([4, 5, 8, 10])
        a = random.randint(1, b - 1)
        if math.gcd(a, b) != 1:
            continue
        # Want (k0 + x) / (n0 + x) = a / b  =>  x = (a*n0 - b*k0) / (b - a)
        num = a * n0 - b * k0
        den = b - a
        if num > 0 and num % den == 0:
            x_ans = num // den
            if 2 <= x_ans <= 120:
                break
    kq_str = str(x_ans)
    noidungcauhoi = (
        'Trong $%d$ lần thử đầu tiên của một phép thử ngẫu nhiên, sự kiện $E$ xảy ra $%d$ lần. '
        'Hỏi cần thực hiện thêm bao nhiêu lần thử nữa mà ở tất cả các lần thêm đó sự kiện $E$ đều xảy ra '
        'để xác suất thực nghiệm mới của $E$ đạt đúng bằng $\\dfrac{%d}{%d}$?'
    ) % (n0, k0, a, b)
    loigiai = (
        'Gọi số lần thử cần thực hiện thêm là $x$ ($x \\in \\mathbb{N}^*$). Khi đó tổng số lần thử là $%d + x$ và số lần sự kiện $E$ xảy ra là $%d + x$.\\\\\n'
        'Ta có $\\dfrac{%d + x}{%d + x} = \\dfrac{%d}{%d} \\Rightarrow %d(%d + x) = %d(%d + x)$\\\\\n'
        '$\\Rightarrow %d + %dx = %d + %dx \\Rightarrow %dx = %d \\Rightarrow x = %d$.\\\\\n'
        'Vậy cần thực hiện thêm $%d$ lần.'
    ) % (
        n0, k0, k0, n0, a, b, b, k0, a, n0,
        b * k0, b, a * n0, a, b - a, a * n0 - b * k0, x_ans, x_ans
    )
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
