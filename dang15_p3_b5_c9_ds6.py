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
def bt_dang15_p3_b5_c9_ds6(self):
    while True:
        X = random.sample(range(-8, 10), 4)
        Y = random.sample(range(-8, 10), 4)
        if min(X) < 0 < max(X) and min(Y) < 0 < max(Y):
            k_min = max(X) + max(Y)
            prods = [u * v for u in X for v in Y]
            m_max = min(prods)
            ans = k_min - m_max
            if -99 <= ans <= 999 and len(str(ans)) <= 4:
                break
    random.shuffle(X)
    random.shuffle(Y)
    sX = '; '.join(str(v) for v in X)
    sY = '; '.join(str(v) for v in Y)
    noidungcauhoi = (
        'Cho hai tập hợp số nguyên $X = \\{%s\\}$ và $Y = \\{%s\\}$. '
        'Chọn ngẫu nhiên một số $x \\in X$ và một số $y \\in Y$. '
        'Gọi $k$ là số nguyên nhỏ nhất để sự kiện “$x + y \\le k$” luôn xảy ra (sự kiện chắc chắn), '
        'và $m$ là số nguyên lớn nhất để sự kiện “$x \\cdot y < m$” không bao giờ xảy ra (sự kiện không thể). '
        'Tính $k - m$.'
    ) % (sX, sY)
    loigiai = (
        'Giá trị lớn nhất của tổng $x + y$ là $\\max(X) + \\max(Y) = %d + (%d) = %d$. '
        'Để $x + y \\le k$ luôn đúng với mọi cặp $(x; y)$, số nguyên nhỏ nhất là $k = %d$.\\\\\n'
        'Xét các tích $x \\cdot y$ khi $x \\in X, y \\in Y$, giá trị nhỏ nhất của $x \\cdot y$ là $%d$. '
        'Để $x \\cdot y < m$ không bao giờ xảy ra, phải có $m \\le %d$, nên số nguyên lớn nhất là $m = %d$.\\\\\n'
        'Vậy $k - m = %d - (%d) = %d$.'
    ) % (max(X), max(Y), k_min, k_min, m_max, m_max, m_max, k_min, m_max, ans)
    return _p3_wrap(noidungcauhoi, str(ans), loigiai)
