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
def bt_dang7_p4_b5_c9_ds6(self):
    p, q = random.choice([(3, 4), (3, 5), (4, 5), (3, 7)])
    while True:
        L = random.randint(10, 20)
        R = L + random.randint(18, 25)
        A = [n for n in range(L, R + 1) if n % p == 0]
        B = [n for n in range(L, R + 1) if n % q == 0]
        A_or_B = sorted(set(A) | set(B))
        neither = [n for n in range(L, R + 1) if n not in A_or_B]
        if len(set(A) & set(B)) >= 1 and len(neither) >= 5:
            break
    tot = R - L + 1
    noidungcauhoi = (
        'Chọn ngẫu nhiên một số tự nhiên $n$ thuộc tập hợp $M = \\{x \\in \\mathbb{N} \\mid %d \\le x \\le %d\\}$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Phép thử trên có tất cả bao nhiêu kết quả có thể xảy ra?\n'
        '\\item Liệt kê các kết quả thuận lợi cho sự kiện $A$: “$n$ chia hết cho $%d$” và sự kiện $B$: “$n$ chia hết cho $%d$”.\n'
        '\\item Liệt kê các kết quả để ít nhất một trong hai sự kiện $A$ hoặc $B$ xảy ra, và đếm số kết quả để cả hai sự kiện $A, B$ đều không xảy ra.\n'
        '\\end{enumEX}'
    ) % (L, R, p, q)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Số kết quả có thể xảy ra là số phần tử của $M$: $%d - %d + 1 = %d$ (kết quả).\n'
        '\\item Liệt kê trong đoạn từ $%d$ đến $%d$:\\\\\n'
        '- Tập kết quả thuận lợi cho $A$ ($\\vdots %d$): $\\{%s\\}$ (có $%d$ số).\\\\\n'
        '- Tập kết quả thuận lợi cho $B$ ($\\vdots %d$): $\\{%s\\}$ (có $%d$ số).\n'
        '\\item Kết quả để $A$ hoặc $B$ xảy ra (gộp hai tập hợp và bỏ phần trùng):\\\\\n'
        '$\\{%s\\}$ (gồm $%d$ kết quả).\\\\\n'
        'Số kết quả để cả $A$ và $B$ đều không xảy ra là: $%d - %d = %d$ (kết quả).\n'
        '\\end{enumEX}'
    ) % (
        R, L, tot,
        L, R, p, '; '.join(str(x) for x in A), len(A),
        q, '; '.join(str(x) for x in B), len(B),
        '; '.join(str(x) for x in A_or_B), len(A_or_B),
        tot, len(A_or_B), len(neither)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
