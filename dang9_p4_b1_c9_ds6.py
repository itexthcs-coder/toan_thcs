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


def bt_dang9_p4_b1_c9_ds6(self):
    s1 = random.sample(range(10, 30), 6)
    s2 = random.sample(range(12, 32), 6)
    sum1, sum2 = sum(s1), sum(s2)
    while sum1 == sum2:
        s2 = random.sample(range(12, 32), 6)
        sum2 = sum(s2)
    avg1 = _fmt_dec((Decimal(sum1) / Decimal(6)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
    avg2 = _fmt_dec((Decimal(sum2) / Decimal(6)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
    r1 = max(s1) - min(s1)
    r2 = max(s2) - min(s2)
    noidungcauhoi = (
        'Cho hai dãy số liệu sau đây:\\\\\n'
        'Dãy $I$: %s.\\\\\n'
        'Dãy $II$: %s.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính tổng và trung bình cộng của mỗi dãy số liệu (làm tròn trung bình cộng đến chữ số thập phân thứ nhất và dùng dấu phẩy).\n'
        '\\item Tính biên độ (hiệu giữa giá trị lớn nhất và nhỏ nhất) của từng dãy rồi cho biết dãy nào có các số liệu phân tán rộng hơn theo biên độ đó.\n'
        '\\end{enumEX}'
    ) % ('; '.join('$%d$' % v for v in s1), '; '.join('$%d$' % v for v in s2))
    cmp_r = ('Dãy $I$ phân tán rộng hơn dãy $II$ (vì $%d > %d$)' % (r1, r2)) if r1 > r2 else (('Dãy $II$ phân tán rộng hơn dãy $I$ (vì $%d > %d$)' % (r2, r1)) if r2 > r1 else ('Hai dãy có độ phân tán theo biên độ bằng nhau ($%d = %d$)' % (r1, r2)))
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Dãy $I$ có tổng bằng $%d$, trung bình cộng bằng $\\dfrac{%d}{6} \\approx %s$.\\\\\n'
        'Dãy $II$ có tổng bằng $%d$, trung bình cộng bằng $\\dfrac{%d}{6} \\approx %s$.\n'
        '\\item Biên độ của dãy $I$ là: $%d - %d = %d$.\\\\\n'
        'Biên độ của dãy $II$ là: $%d - %d = %d$.\\\\\n'
        'Kết luận: %s.\n'
        '\\end{enumEX}'
    ) % (sum1, sum1, avg1, sum2, sum2, avg2, max(s1), min(s1), r1, max(s2), min(s2), r2, cmp_r)
    return _p4_wrap(noidungcauhoi, loigiai)
