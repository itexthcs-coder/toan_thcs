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
def bt_dang15_p4_b6_c9_ds6(self):
    pool = [12, 15, 18, 20, 21, 24, 25, 30, 32, 35, 36, 40, 42, 45, 48, 50, 54, 60]
    while True:
        nums = [random.choice(pool) for _ in range(20)]
        k2 = sum(1 for v in nums if v % 2 == 0)
        k3 = sum(1 for v in nums if v % 3 == 0)
        k5 = sum(1 for v in nums if v % 5 == 0)
        k6 = sum(1 for v in nums if v % 6 == 0)
        if k2 >= 5 and k3 >= 5 and k5 >= 4 and k6 >= 3:
            break
    fmt = lambda k: ('\\dfrac{%d}{%d}' % (Fraction(k, 20).numerator, Fraction(k, 20).denominator), _fmt_dec(Decimal(k) / Decimal(20)))
    f2, d2 = fmt(k2)
    f3, d3 = fmt(k3)
    f5, d5 = fmt(k5)
    f6, d6 = fmt(k6)
    nums_s = '; '.join('$%d$' % x for x in nums)
    noidungcauhoi = (
        'Thực hiện $20$ lần thí nghiệm rút ngẫu nhiên hai thẻ chữ số để ghép thành số tự nhiên có hai chữ số, thu được dãy $20$ số sau:\\\\\n%s.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Đếm số lần thu được số chia hết cho $2$; chia hết cho $3$; chia hết cho $5$; chia hết cho cả $2$ và $3$.\n'
        '\\item Tính xác suất thực nghiệm (dưới dạng phân số tối giản và số thập phân) cho từng sự kiện ở câu a.\n'
        '\\end{enumEX}'
    ) % nums_s
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Đếm trong $20$ số đã cho:\\\\\n'
        '- Có $%d$ số chia hết cho $2$; $%d$ số chia hết cho $3$; $%d$ số chia hết cho $5$; $%d$ số chia hết cho cả $2$ và $3$ (tức chia hết cho $6$).\n'
        '\\item Tính xác suất thực nghiệm tương ứng:\\\\\n'
        '- Chia hết cho $2$: $\\dfrac{%d}{20} = %s = %s$.\\\\\n'
        '- Chia hết cho $3$: $\\dfrac{%d}{20} = %s = %s$.\\\\\n'
        '- Chia hết cho $5$: $\\dfrac{%d}{20} = %s = %s$.\\\\\n'
        '- Chia hết cho cả $2$ và $3$: $\\dfrac{%d}{20} = %s = %s$.\n'
        '\\end{enumEX}'
    ) % (k2, k3, k5, k6, k2, f2, d2, k3, f3, d3, k5, f5, d5, k6, f6, d6)
    return _p4_wrap(noidungcauhoi, loigiai)
