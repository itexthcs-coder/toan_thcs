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
def bt_dang12_p4_b5_c9_ds6(self):
    while True:
        A = sorted(random.sample(range(-6, 7), 3))
        B = sorted(random.sample(range(-6, 7), 3))
        if A[0] < 0 < A[-1] and B[0] < 0 < B[-1] and 0 not in A and 0 not in B:
            break
    sums = sorted({u + v for u in A for v in B})
    prods = sorted({u * v for u in A for v in B})
    pos_pairs = [(u, v) for u in A for v in B if u * v > 0]
    k_min = max(A) + max(B)
    noidungcauhoi = (
        'Cho hai tập hợp số nguyên $A = \\{%s\\}$ và $B = \\{%s\\}$. Chọn ngẫu nhiên một số $x \\in A$ và một số $y \\in B$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Liệt kê tập hợp các giá trị phân biệt có thể của tổng $x + y$ và tích $x \\cdot y$.\n'
        '\\item Liệt kê các cặp $(x; y)$ thuận lợi cho sự kiện “$x \\cdot y > 0$”. Đây có phải là sự kiện chắc chắn hay không thể không? Vì sao?\n'
        '\\item Tìm số nguyên $k$ nhỏ nhất để sự kiện “$x + y \\le k$” luôn xảy ra với mọi cách chọn $(x; y)$.\n'
        '\\end{enumEX}'
    ) % ('; '.join(str(v) for v in A), '; '.join(str(v) for v in B))
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Lần lượt tính $x + y$ và $x \\cdot y$ cho $9$ cặp $(x; y)$:\\\\\n'
        '- Tập giá trị phân biệt của tổng $x + y$ là $\\{%s\\}$.\\\\\n'
        '- Tập giá trị phân biệt của tích $x \\cdot y$ là $\\{%s\\}$.\n'
        '\\item Tích $x \\cdot y > 0$ khi $x$ và $y$ cùng dấu (cùng dương hoặc cùng âm), gồm các cặp:\\\\\n%s.\\\\\n'
        'Đây không phải sự kiện chắc chắn (vì vẫn có cặp trái dấu như $(%d; %d)$ cho tích âm) và cũng không phải sự kiện không thể.\n'
        '\\item Giá trị lớn nhất của tổng $x + y$ là $\\max(A) + \\max(B) = %d + %d = %d$.\\\\\n'
        'Do đó số nguyên nhỏ nhất để $x + y \\le k$ luôn đúng là $k = %d$.\n'
        '\\end{enumEX}'
    ) % (
        '; '.join(str(v) for v in sums),
        '; '.join(str(v) for v in prods),
        ', '.join('(%d; %d)' % p for p in pos_pairs),
        A[0], B[-1],
        max(A), max(B), k_min, k_min
    )
    return _p4_wrap(noidungcauhoi, loigiai)
